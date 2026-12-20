"""Construit (ou complète) la base SQLite de UniMap.

Remplace les anciens scripts init_db.py, geoload.py, populate_db.py,
reset.py et geodump.py. On peut le relancer sans risque : ce qui est déjà
en base n'est pas refait.

    python build_db.py              # tables + géocodage + détails
    python build_db.py --limit 5    # géocode au plus 5 nouvelles universités
    python build_db.py --reset      # vide les universités puis reconstruit tout

Étapes :
  1. crée les tables si elles n'existent pas
  2. met à jour une ancienne base (favoris, ancienne table users)
  3. géocode les universités de data/universities.data qui manquent
  4. ajoute les descriptions, filières et langues de data/university_details.json
"""
import argparse
import json
import sqlite3
import time
import urllib.error
import urllib.parse
import urllib.request

from config import DB_PATH, DETAILS_FILE, UNIVERSITIES_FILE

# Service de géocodage du cours Py4E (copie d'OpenStreetMap Nominatim)
GEOCODE_URL = 'https://py4e-data.dr-chuck.net/opengeo?'

SCHEMA = '''
CREATE TABLE IF NOT EXISTS universities (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT,
    city        TEXT,
    country     TEXT,
    lat         REAL,
    lng         REAL,
    geodata     TEXT,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS university_details (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    university_id   INTEGER,
    description     TEXT,
    website         TEXT,
    founded_year    INTEGER,
    student_count   INTEGER,
    tuition_info    TEXT,
    ranking         TEXT,
    updated_at      DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS fields_of_study (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    university_id   INTEGER,
    field_name      TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS languages (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    university_id   INTEGER,
    language_name   TEXT NOT NULL
);
-- Les favoris sont liés au nom d'utilisateur du compte Java (MySQL)
CREATE TABLE IF NOT EXISTS favorites (
    username        TEXT,
    university_id   INTEGER,
    PRIMARY KEY (username, university_id)
);
CREATE INDEX IF NOT EXISTS idx_universities_country ON universities(country);
'''


def create_tables(cur):
    cur.executescript(SCHEMA)


def migrate_old_schema(cur):
    """Adapte une base créée avec l'ancien code (login Flask)."""
    columns = [row[1] for row in cur.execute('PRAGMA table_info(favorites)')]
    if 'user_id' in columns:
        # Seuls les favoris enregistrés avec un nom d'utilisateur Java sont gardés.
        cur.executescript('''
            ALTER TABLE favorites RENAME TO favorites_old;
            CREATE TABLE favorites (
                username        TEXT,
                university_id   INTEGER,
                PRIMARY KEY (username, university_id)
            );
            INSERT OR IGNORE INTO favorites (username, university_id)
                SELECT user_id, university_id FROM favorites_old
                WHERE typeof(user_id) = 'text';
            DROP TABLE favorites_old;
        ''')
        print('Favoris migrés vers le nom d\'utilisateur Java.')

    # L'ancienne table users (login Flask) n'est plus utilisée.
    cur.execute('DROP TABLE IF EXISTS users')
    cur.execute('DROP INDEX IF EXISTS idx_country')


def reset(cur):
    for table in ('fields_of_study', 'languages', 'university_details', 'universities'):
        cur.execute(f'DELETE FROM {table}')
    print('Universités et détails supprimés.')


def read_universities_file():
    """Chaque ligne : Nom, Ville, Pays"""
    universities = []
    with open(UNIVERSITIES_FILE, encoding='utf-8') as fh:
        for line in fh:
            address = line.strip()
            if not address:
                continue
            parts = [p.strip() for p in address.split(',')]
            parts += [''] * (3 - len(parts))
            universities.append((address, parts[0], parts[1], parts[2]))
    return universities


def geocode(address):
    """Renvoie (lat, lng, json_brut) ; lat et lng valent None si introuvable."""
    url = GEOCODE_URL + urllib.parse.urlencode({'q': address})
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read().decode()
    js = json.loads(data)
    if not js.get('features'):
        return None, None, data
    lng, lat = js['features'][0]['geometry']['coordinates'][:2]
    return lat, lng, data


def load_coordinates(conn, cur, limit):
    done = not_found = 0
    for address, name, city, country in read_universities_file():
        if cur.execute('SELECT 1 FROM universities WHERE name=? AND city=?',
                       (name, city)).fetchone():
            continue
        if done >= limit:
            print(f'Limite de {limit} atteinte : relance le script pour continuer.')
            break

        print('Géocodage :', address)
        try:
            lat, lng, data = geocode(address)
        except (urllib.error.URLError, json.JSONDecodeError) as e:
            print('  Erreur :', e)
            continue

        if lat is None:
            not_found += 1
            print('  Introuvable, enregistrée sans coordonnées.')
        cur.execute(
            'INSERT INTO universities (name, city, country, lat, lng, geodata) '
            'VALUES (?, ?, ?, ?, ?, ?)',
            (name, city, country, lat, lng, data))
        conn.commit()
        done += 1

        if done % 10 == 0:
            time.sleep(5)  # pour ne pas surcharger le service

    print(f'Géocodage : {done} ajoutée(s), {not_found} sans coordonnées.')


def load_details(cur):
    with open(DETAILS_FILE, encoding='utf-8') as fh:
        details = json.load(fh)

    added = 0
    for u in details:
        row = cur.execute('SELECT id FROM universities WHERE name=?', (u['name'],)).fetchone()
        if not row:
            print('Pas encore en base, détails ignorés :', u['name'])
            continue
        uni_id = row[0]
        if cur.execute('SELECT 1 FROM university_details WHERE university_id=?',
                       (uni_id,)).fetchone():
            continue

        cur.execute('''
            INSERT INTO university_details
            (university_id, description, website, founded_year, student_count, tuition_info, ranking)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (uni_id, u['description'], u['website'], u['founded_year'],
              u['student_count'], u['tuition_info'], u['ranking']))
        cur.executemany('INSERT INTO fields_of_study (university_id, field_name) VALUES (?, ?)',
                        [(uni_id, f) for f in u['fields']])
        cur.executemany('INSERT INTO languages (university_id, language_name) VALUES (?, ?)',
                        [(uni_id, lang) for lang in u['languages']])
        added += 1
    print(f'Détails : {added} université(s) complétée(s).')


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--limit', type=int, default=20,
                        help='nombre maximum de géocodages par lancement (défaut : 20)')
    parser.add_argument('--reset', action='store_true',
                        help='vide les universités et leurs détails avant de reconstruire')
    args = parser.parse_args()

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    create_tables(cur)
    migrate_old_schema(cur)
    if args.reset:
        reset(cur)
    conn.commit()

    load_coordinates(conn, cur, args.limit)
    load_details(cur)
    conn.commit()
    conn.close()
    print('Base prête :', DB_PATH)


if __name__ == '__main__':
    main()
