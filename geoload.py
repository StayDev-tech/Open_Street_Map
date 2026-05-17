import urllib.request, urllib.parse, urllib.error
import sqlite3, json, time, ssl

serviceurl = 'https://py4e-data.dr-chuck.net/opengeo?'

conn = sqlite3.connect('CA_universities.sqlite')
cur  = conn.cursor()

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode    = ssl.CERT_NONE

fh = open("universities.data", encoding="utf-8")
count   = 0
nofound = 0

for line in fh:
    if count >= 20:
        print('Retrieved 20 locations, restart to retrieve more')
        break

    address = line.strip()
    if not address:
        continue

    parts   = [p.strip() for p in address.split(',')]
    name    = parts[0] if len(parts) > 0 else address
    city    = parts[1] if len(parts) > 1 else ''
    country = parts[2] if len(parts) > 2 else ''

    existing = cur.execute(
        'SELECT id FROM universities WHERE name=? AND city=?',
        (name, city)).fetchone()

    if existing:
        print('Already in database:', name)
        continue

    parms = {'q': address}
    url   = serviceurl + urllib.parse.urlencode(parms)
    print('Retrieving', url)

    try:
        uh   = urllib.request.urlopen(url, context=ctx)
        data = uh.read().decode()
        print('Retrieved', len(data), 'characters')
        count += 1
    except Exception as e:
        print('Network error:', e)
        continue

    try:
        js = json.loads(data)
    except:
        print('Invalid JSON')
        continue

    if not js or 'features' not in js:
        print('Download error')
        break

    if len(js['features']) == 0:
        print('Location not found for:', name)
        nofound += 1
        cur.execute(
            'INSERT OR IGNORE INTO universities (name, city, country, geodata) VALUES (?,?,?,?)',
            (name, city, country, data))
        conn.commit()
        continue

    lat = js['features'][0]['geometry']['coordinates'][1]
    lng = js['features'][0]['geometry']['coordinates'][0]

    cur.execute(
        'INSERT OR IGNORE INTO universities (name, city, country, lat, lng, geodata) VALUES (?,?,?,?,?,?)',
        (name, city, country, lat, lng, data))
    conn.commit()
    print('Saved:', name, '|', lat, lng)

    if count % 10 == 0:
        print('Pausing...')
        time.sleep(5)

fh.close()
print('Done.', count, 'universities saved,', nofound, 'not found.')




# import urllib.request, urllib.parse, urllib.error
# import http
# import sqlite3
# import json
# import time
# import ssl
# import sys

# # https://py4e-data.dr-chuck.net/opengeo?q=Ann+Arbor%2C+MI
# serviceurl = 'https://py4e-data.dr-chuck.net/opengeo?'

# # Additional detail for urllib
# # http.client.HTTPConnection.debuglevel = 1

# conn = sqlite3.connect('CA_universities.sqlite')
# cur = conn.cursor()

# cur.execute('''
# CREATE TABLE IF NOT EXISTS Universities (address TEXT, geodata TEXT)''')

# # Ignore SSL certificate errors
# ctx = ssl.create_default_context()
# ctx.check_hostname = False
# ctx.verify_mode = ssl.CERT_NONE

# fh = open("universities.data")
# count = 0
# nofound = 0
# for line in fh:
#     if count > 20 :
#         print('Retrieved 20 locations, restart to retrieve more')
#         break

#     address = line.strip()
#     print('')
#     cur.execute("SELECT geodata FROM Universities WHERE address= ?",
#         (memoryview(address.encode()), ))

#     try:
#         data = cur.fetchone()[0]
#         print("Found in database", address)
#         continue
#     except:
#         pass

#     parms = dict()
#     parms['q'] = address

#     url = serviceurl + urllib.parse.urlencode(parms)

#     print('Retrieving', url)
#     uh = urllib.request.urlopen(url, context=ctx)
#     data = uh.read().decode()
#     print('Retrieved', len(data), 'characters', data[:20].replace('\n', ' '))
#     count = count + 1

#     try:
#         js = json.loads(data)
#     except:
#         print(data)  # We print in case unicode causes an error
#         continue

#     if not js or 'features' not in js:
#         print('==== Download error ===')
#         print(data)
#         break

#     if len(js['features']) == 0:
#         print('==== Object not found ====')
#         nofound = nofound + 1

#     cur.execute('''INSERT INTO Universities (address, geodata)
#         VALUES ( ?, ? )''',
#         (memoryview(address.encode()), memoryview(data.encode()) ) )

#     conn.commit()

#     if count % 10 == 0 :
#         print('Pausing for a bit...')
#         time.sleep(5)

# if nofound > 0:
#     print('Number of features for which the location could not be found:', nofound)

# print("Run geodump.py to read the data from the database so you can vizualize it on a map.")

