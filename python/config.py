"""Configuration de l'application Flask.

Les valeurs secrètes sont lues dans le fichier .env à la racine du projet
(voir .env.example). Ce fichier n'est jamais envoyé sur GitHub.
"""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / '.env')

DATA_DIR          = BASE_DIR / 'data'
DB_PATH           = DATA_DIR / 'CA_universities.sqlite'
UNIVERSITIES_FILE = DATA_DIR / 'universities.data'
DETAILS_FILE      = DATA_DIR / 'university_details.json'


# Clé qui protège les sessions Flask
SECRET_KEY = os.environ.get('FLASK_SECRET_KEY')

# Secret partagé avec le serveur Java : il doit être identique à
# shared.secret dans config.properties côté Eclipse.
SHARED_SECRET = os.environ.get('UNIMAP_SHARED_SECRET')


def check_secrets():
    """Appelée au démarrage de app.py : arrête tout si .env est incomplet."""
    for name in ('FLASK_SECRET_KEY', 'UNIMAP_SHARED_SECRET'):
        if not os.environ.get(name):
            raise RuntimeError(
                f"La variable {name} est manquante : copie .env.example en .env "
                f"à la racine du projet et remplis-la.")


# Adresse de l'application Java (page de connexion), sans / à la fin
JAVA_URL = os.environ.get('JAVA_URL', 'http://localhost:8080/ProjetGeolocUni').rstrip('/')

# Durée de validité (secondes) du jeton envoyé par Java après la connexion
TOKEN_MAX_AGE = 300
