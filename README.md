# UniMap : carte des universités africaines

## Description

UniMap affiche des universités d'Afrique centrale et d'Algérie sur une carte interactive (OpenLayers + OpenStreetMap). Pour chaque université : localisation, description, filières, langues d'enseignement, et favoris pour les utilisateurs connectés.

Le projet a deux parties qui fonctionnent ensemble :

| Partie | Rôle | Technologies | Base de données |
|---|---|---|---|
| `java/` | Page d'accueil, inscription, connexion | Java EE (Jakarta, Tomcat 10.1), Eclipse | MySQL `geouni_db` |
| `python/` | Carte, fiches des universités, favoris | Python, Flask, OpenLayers | SQLite |

Il s'inspire du projet « Geodata » du cours **Python for Everybody (Py4E)** du Dr Charles Severance.

## Comment les deux parties sont liées

1. L'utilisateur arrive sur `Accueil.jsp` (Java), puis se connecte sur `Login_pg.jsp`.
2. `Logservelet` vérifie le mot de passe dans MySQL.
3. Si c'est bon, Java redirige vers Flask : `http://localhost:5000/auth?user=…&exp=…&sig=…`. Le paramètre `sig` est une signature HMAC-SHA256 faite avec un secret partagé (`shared.secret` côté Java, `UNIMAP_SHARED_SECRET` côté Python). Flask vérifie la signature et la date d'expiration (5 minutes) avant d'ouvrir la session.
4. La déconnexion sur la carte vide la session Flask puis renvoie vers `Logoutservelet` (Java).

Les favoris sont enregistrés dans SQLite avec le nom d'utilisateur du compte Java.

## Structure

```
Open_Street_Map/
├── python/
│   ├── app.py                 serveur Flask (carte + API)
│   ├── config.py              réglages (lit le fichier .env)
│   ├── build_db.py            crée et remplit la base SQLite
│   ├── data/
│   │   ├── universities.data          liste des universités (Nom, Ville, Pays)
│   │   └── university_details.json    descriptions, filières, langues
│   └── templates/index.html   page de la carte
├── java/                      copie du projet Eclipse ProjetGeolocUni
│   └── src/main/
│       ├── java/gestion/      connexion MySQL, config, mots de passe, jeton
│       ├── java/gestion2/     servlets (connexion, inscription, déconnexion)
│       └── webapp/            pages JSP et CSS
├── .env.example
└── requirements.txt
```

Le projet Eclipse lui-même se trouve dans `Beginner_Python_Projects/ProjetGeolocUni`. Le dossier `java/` en est une copie pour GitHub : quand tu modifies le Java dans Eclipse, recopie les fichiers de `src/main` ici.

## Installation (une seule fois)

### Python

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Copie `.env.example` en `.env` et remplis `FLASK_SECRET_KEY` et `UNIMAP_SHARED_SECRET`.

### Java (Eclipse)

1. Dans `ProjetGeolocUni/src/main/java`, copie `config.properties.example` en `config.properties` et remplis-le. `shared.secret` doit être **exactement** la même valeur que `UNIMAP_SHARED_SECRET` dans `.env`.
2. Le driver `mysql-connector-j` doit être dans `src/main/webapp/WEB-INF/lib`.
3. Les mots de passe sont maintenant hachés (PBKDF2), ce qui demande une colonne assez longue. Dans MySQL :

   ```sql
   ALTER TABLE utilisateurs MODIFY password VARCHAR(255) NOT NULL;
   ```

   Les anciens comptes dont le mot de passe était en clair continuent de marcher : il est remplacé par sa version hachée à la première connexion.

## Lancer le projet

1. Construire la base (la première fois, ou après avoir ajouté des universités dans `universities.data`) :

   ```bash
   cd python
   python build_db.py
   ```

   Le script géocode au plus 20 nouvelles universités par lancement (`--limit` pour changer). `--reset` vide les universités avant de tout refaire. Il faut une connexion internet pour le géocodage.

2. Démarrer MySQL, puis le serveur Tomcat depuis Eclipse.
3. Démarrer Flask :

   ```bash
   cd python
   python app.py
   ```

4. Ouvrir http://localhost:8080/ProjetGeolocUni/Accueil.jsp

## Remerciements

Projet adapté du cours **Python for Everybody (Py4E)** du Dr Charles Severance.

## Réalisation

Projet réalisé par Stacey Kemgo.
