import sqlite3

conn = sqlite3.connect('CA_universities.sqlite')
cur  = conn.cursor()

details = [
    {
        "name": "University of Yaoundé I",
        "description": "La plus grande université du Cameroun fondée en 1962, reconnue pour ses programmes en sciences, médecine et droit.",
        "website": "https://www.uy1.uninet.cm",
        "founded_year": 1962,
        "student_count": 50000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#1 Cameroun",
        "fields": ["Sciences", "Médecine", "Droit", "Lettres", "Pharmacie"],
        "languages": ["Français", "Anglais"]
    },
    {
        "name": "University of Yaoundé II",
        "description": "Spécialisée en sciences sociales, juridiques et économiques, fondée en 1993.",
        "website": "https://www.uy2.uninet.cm",
        "founded_year": 1993,
        "student_count": 25000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#2 Cameroun",
        "fields": ["Droit", "Sciences Économiques", "Sciences Sociales", "Relations Internationales"],
        "languages": ["Français"]
    },
    {
        "name": "University of Douala",
        "description": "Université principale de la capitale économique du Cameroun, forte en commerce et ingénierie.",
        "website": "https://www.univ-douala.cm",
        "founded_year": 1977,
        "student_count": 40000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#3 Cameroun",
        "fields": ["Commerce", "Ingénierie", "Sciences", "Lettres", "Médecine"],
        "languages": ["Français", "Anglais"]
    },
    {
        "name": "University of Buea",
        "description": "Principale université anglophone du Cameroun, réputée pour ses programmes technologiques.",
        "website": "https://www.ubuea.cm",
        "founded_year": 1993,
        "student_count": 20000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#4 Cameroun",
        "fields": ["Sciences", "Technologies", "Lettres", "Sciences Sociales"],
        "languages": ["Anglais"]
    },
    {
        "name": "University of Dschang",
        "description": "Reconnue pour ses programmes en agriculture et agronomie dans l'Ouest Cameroun.",
        "website": "https://www.univ-dschang.org",
        "founded_year": 1977,
        "student_count": 30000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#5 Cameroun",
        "fields": ["Agriculture", "Agronomie", "Sciences", "Ingénierie", "Médecine Vétérinaire"],
        "languages": ["Français"]
    },
    {
        "name": "University of Ngaoundéré",
        "description": "Université publique du Nord Cameroun, spécialisée en sciences et technologies agroalimentaires.",
        "website": "https://www.univ-ndere.cm",
        "founded_year": 1982,
        "student_count": 15000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#6 Cameroun",
        "fields": ["Sciences Agroalimentaires", "Sciences", "Ingénierie", "Lettres"],
        "languages": ["Français"]
    },
    {
        "name": "University of Maroua",
        "description": "Université publique de l'Extrême-Nord du Cameroun, créée en 2008.",
        "website": "https://www.univ-maroua.cm",
        "founded_year": 2008,
        "student_count": 10000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#7 Cameroun",
        "fields": ["Sciences", "Lettres", "Sciences Humaines", "Droit"],
        "languages": ["Français", "Arabe"]
    },
    {
        "name": "University of Bamenda",
        "description": "Université publique anglophone du Nord-Ouest du Cameroun, créée en 2010.",
        "website": "https://www.uniba.cm",
        "founded_year": 2010,
        "student_count": 15000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#8 Cameroun",
        "fields": ["Sciences", "Éducation", "Lettres", "Sciences Sociales"],
        "languages": ["Anglais"]
    },
    {
        "name": "Catholic University of Central Africa",
        "description": "Institution catholique privée d'enseignement supérieur en Afrique Centrale, fondée en 1991.",
        "website": "https://www.catuc.org",
        "founded_year": 1991,
        "student_count": 8000,
        "tuition_info": "Payant (privé)",
        "ranking": "Top privée Cameroun",
        "fields": ["Philosophie", "Théologie", "Droit", "Sciences Sociales", "Informatique"],
        "languages": ["Français", "Anglais"]
    },
    {
        "name": "ICT University",
        "description": "Université privée spécialisée en technologies de l'information et de la communication.",
        "website": "https://www.ict-university.net",
        "founded_year": 2010,
        "student_count": 5000,
        "tuition_info": "Payant (privé)",
        "ranking": "Top tech privée",
        "fields": ["Informatique", "Télécommunications", "Business", "Cybersécurité"],
        "languages": ["Anglais", "Français"]
    },
    {
        "name": "Université Omar Bongo",
        "description": "La plus grande et plus ancienne université du Gabon, fondée en 1970.",
        "website": "https://www.univ-ob.ga",
        "founded_year": 1970,
        "student_count": 20000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#1 Gabon",
        "fields": ["Droit", "Sciences Humaines", "Sciences", "Lettres", "Économie"],
        "languages": ["Français"]
    },
    {
        "name": "Université des Sciences et Techniques de Masuku",
        "description": "Université scientifique et technique du Gabon, spécialisée en sciences fondamentales et appliquées.",
        "website": "https://www.ustm.ga",
        "founded_year": 1986,
        "student_count": 5000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#2 Gabon",
        "fields": ["Sciences", "Technologies", "Médecine", "Ingénierie"],
        "languages": ["Français"]
    },
    {
        "name": "Université Marien Ngouabi",
        "description": "Principale université publique de la République du Congo, fondée en 1971.",
        "website": "https://www.umng.cg",
        "founded_year": 1971,
        "student_count": 35000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#1 Congo",
        "fields": ["Sciences", "Droit", "Médecine", "Lettres", "Sciences Économiques"],
        "languages": ["Français"]
    },
    {
        "name": "Université de Kinshasa",
        "description": "La plus grande et plus ancienne université de RD Congo, fondée en 1954.",
        "website": "https://www.unikin.ac.cd",
        "founded_year": 1954,
        "student_count": 60000,
        "tuition_info": "Payant (faible)",
        "ranking": "#1 RDC",
        "fields": ["Médecine", "Droit", "Sciences", "Ingénierie", "Lettres", "Polytechnique"],
        "languages": ["Français"]
    },
    {
        "name": "Université de Lubumbashi",
        "description": "Deuxième université de RD Congo, reconnue pour ses programmes en sciences minières.",
        "website": "https://www.unilu.ac.cd",
        "founded_year": 1955,
        "student_count": 25000,
        "tuition_info": "Payant (faible)",
        "ranking": "#2 RDC",
        "fields": ["Mines", "Sciences", "Droit", "Médecine", "Polytechnique"],
        "languages": ["Français"]
    },
    {
        "name": "Université de Kisangani",
        "description": "Université publique de l'Est de la RD Congo, importante pour le développement académique de la région.",
        "website": "https://www.unikis.ac.cd",
        "founded_year": 1963,
        "student_count": 15000,
        "tuition_info": "Payant (faible)",
        "ranking": "#3 RDC",
        "fields": ["Sciences", "Lettres", "Droit", "Sciences Économiques"],
        "languages": ["Français"]
    },
    {
        "name": "Université de N'Djamena",
        "description": "Principale université de la République du Tchad, fondée en 1971.",
        "website": "https://www.undt.td",
        "founded_year": 1971,
        "student_count": 20000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#1 Tchad",
        "fields": ["Sciences", "Lettres", "Droit", "Médecine", "Sciences Humaines"],
        "languages": ["Français", "Arabe"]
    },
    {
        "name": "Université de Moundou",
        "description": "Université publique du Sud du Tchad, créée pour décentraliser l'enseignement supérieur tchadien.",
        "website": "https://www.univ-moundou.td",
        "founded_year": 2008,
        "student_count": 8000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#2 Tchad",
        "fields": ["Sciences", "Lettres", "Droit", "Sciences de l'Éducation"],
        "languages": ["Français", "Arabe"]
    },
    {
        "name": "Université de Bangui",
        "description": "Unique université publique de la République Centrafricaine, fondée en 1969.",
        "website": "https://www.univbangui.net",
        "founded_year": 1969,
        "student_count": 10000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#1 RCA",
        "fields": ["Sciences", "Droit", "Lettres", "Sciences de la Santé"],
        "languages": ["Français", "Sango"]
    },
    {
        "name": "Université d'Alger 1",
        "description": "La plus ancienne et plus grande université d'Algérie, fondée en 1909. Centre académique national.",
        "website": "https://www.univ-alger.dz",
        "founded_year": 1909,
        "student_count": 60000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#1 Algérie",
        "fields": ["Droit", "Sciences Politiques", "Médecine", "Lettres", "Sciences Humaines"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université des Sciences et de la Technologie Houari Boumediene",
        "description": "Principale université scientifique et technique d'Algérie, fondée en 1974 à Alger.",
        "website": "https://www.usthb.dz",
        "founded_year": 1974,
        "student_count": 40000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#2 Algérie",
        "fields": ["Informatique", "Mathématiques", "Physique", "Chimie", "Biologie", "Ingénierie"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université de Constantine 1",
        "description": "Première université de l'Est algérien, fondée en 1969. Reconnue pour ses programmes en sciences.",
        "website": "https://www.umc.edu.dz",
        "founded_year": 1969,
        "student_count": 35000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#3 Algérie",
        "fields": ["Sciences", "Médecine", "Ingénierie", "Lettres", "Droit"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université d'Oran 1",
        "description": "Principale université de l'Ouest algérien, fondée en 1965.",
        "website": "https://www.univ-oran1.dz",
        "founded_year": 1965,
        "student_count": 30000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#4 Algérie",
        "fields": ["Sciences", "Médecine", "Droit", "Lettres", "Sciences Économiques"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université Abderrahmane Mira",
        "description": "Université publique de Béjaïa fondée en 1983, forte en sciences et technologie.",
        "website": "https://www.univ-bejaia.dz",
        "founded_year": 1983,
        "student_count": 25000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#5 Algérie",
        "fields": ["Sciences", "Technologie", "Lettres", "Droit", "Sciences Économiques"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université Mouloud Mammeri",
        "description": "Université publique de Tizi Ouzou fondée en 1977, reconnue pour ses programmes en génie civil.",
        "website": "https://www.ummto.dz",
        "founded_year": 1977,
        "student_count": 30000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#6 Algérie",
        "fields": ["Génie Civil", "Sciences", "Lettres", "Droit", "Médecine"],
        "languages": ["Arabe", "Français", "Tamazight"]
    },
    {
        "name": "Université de Annaba",
        "description": "Université publique de l'Est algérien, fondée en 1975. Forte en sciences et ingénierie.",
        "website": "https://www.univ-annaba.dz",
        "founded_year": 1975,
        "student_count": 28000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#7 Algérie",
        "fields": ["Sciences", "Ingénierie", "Médecine", "Lettres", "Droit"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université de Sétif 1",
        "description": "Université publique des Hauts Plateaux algériens, fondée en 1978.",
        "website": "https://www.univ-setif.dz",
        "founded_year": 1978,
        "student_count": 35000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#8 Algérie",
        "fields": ["Sciences", "Médecine", "Droit", "Lettres", "Ingénierie"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université de Tlemcen",
        "description": "Université publique de l'Ouest algérien fondée en 1974, reconnue pour ses programmes en médecine.",
        "website": "https://www.univ-tlemcen.dz",
        "founded_year": 1974,
        "student_count": 40000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#9 Algérie",
        "fields": ["Médecine", "Sciences", "Droit", "Ingénierie", "Lettres"],
        "languages": ["Arabe", "Français"]
    },
    {
        "name": "Université de Blida 1",
        "description": "Université publique de la Mitidja fondée en 1981, forte en aéronautique et ingénierie.",
        "website": "https://www.univ-blida.dz",
        "founded_year": 1981,
        "student_count": 25000,
        "tuition_info": "Gratuit (public)",
        "ranking": "#10 Algérie",
        "fields": ["Aéronautique", "Ingénierie", "Sciences", "Médecine", "Droit"],
        "languages": ["Arabe", "Français"]
    },
]

count = 0
for u in details:
    row = cur.execute(
        'SELECT id FROM universities WHERE name=?', (u['name'],)).fetchone()

    if not row:
        print('Not found in database:', u['name'])
        continue

    uni_id = row[0]

    # Vérifie si les détails existent déjà avant d'insérer
existing = cur.execute(
    'SELECT id FROM university_details WHERE university_id=?', (uni_id,)).fetchone()

if not existing:
    cur.execute('''
        INSERT INTO university_details
        (university_id, description, website, founded_year, student_count, tuition_info, ranking)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (uni_id, u['description'], u['website'], u['founded_year'],
          u['student_count'], u['tuition_info'], u['ranking']))

    for field in u['fields']:
        cur.execute(
            'INSERT OR IGNORE INTO fields_of_study (university_id, field_name) VALUES (?, ?)',
            (uni_id, field))

    for lang in u['languages']:
        cur.execute(
            'INSERT OR IGNORE INTO languages (university_id, language_name) VALUES (?, ?)',
            (uni_id, lang))
else:
    print('Déjà en base, ignoré:', u['name']) 

    count += 1
    print('Done:', u['name'])

conn.commit()
conn.close()
print('\n', count, 'universities updated.')