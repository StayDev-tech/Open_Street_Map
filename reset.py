import sqlite3
conn = sqlite3.connect('CA_universities.sqlite')
cur  = conn.cursor()
cur.execute('DELETE FROM universities')
conn.commit()
conn.close()
print('Table vidée.')