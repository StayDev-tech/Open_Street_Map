# init_db.py
import sqlite3

conn = sqlite3.connect('CA_universities.sqlite')
cur = conn.cursor()

# Table des détails de chaque université
cur.execute('''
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
)''')

# Table des filières
cur.execute('''
CREATE TABLE IF NOT EXISTS fields_of_study (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    university_id   INTEGER,
    field_name      TEXT NOT NULL
)''')

# Table des langues d'enseignement
cur.execute('''
CREATE TABLE IF NOT EXISTS languages (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    university_id   INTEGER,
    language_name   TEXT NOT NULL
)''')

# Table des utilisateurs
cur.execute('''
CREATE TABLE IF NOT EXISTS users (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    email           TEXT UNIQUE NOT NULL,
    password_hash   TEXT NOT NULL,
    role            TEXT DEFAULT 'student',
    created_at      DATETIME DEFAULT CURRENT_TIMESTAMP
)''')

# Table des favoris
cur.execute('''
CREATE TABLE IF NOT EXISTS favorites (
    user_id         INTEGER,
    university_id   INTEGER,
    PRIMARY KEY (user_id, university_id)
)''')

# Index pour accélérer les recherches
cur.execute('CREATE INDEX IF NOT EXISTS idx_country ON Universities(address)')

conn.commit()
conn.close()

print("✅ Base de données initialisée avec succès !")
print("Tables créées : university_details, fields_of_study, languages, users, favorites")