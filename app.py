# app.py
from flask import Flask, jsonify, request, render_template, session, redirect
import sqlite3, hashlib, json

app = Flask(__name__)
# Sécuriser les sessions
app.secret_key = 'unimap_secret_key_2024'
DB = 'CA_universities.sqlite'

# Connexion à la base de données
# ouvre la base de données
# permet d’accéder aux colonnes comme un dictionnaire (row['name'])
def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


# --- PAGE PRINCIPALE ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

# connection avec java 

@app.route('/auth')
def auth_from_java():
    username = request.args.get('user', '')
    if not username:
        return redirect('http://localhost:8080/ProjetGeolocUni/Login_pg.jsp')

    # Crée la session Flask automatiquement
    session['user_id'] = username
    session['email']   = username
    return redirect('/')

# --- LISTE DES UNIVERSITÉS ---
@app.route('/api/universities')
def get_universities():
    country = request.args.get('country', '')
    q       = request.args.get('q', '')
    db      = get_db()

    sql = '''
        SELECT u.id, u.name, u.city, u.country, u.lat, u.lng,
               d.description, d.website, d.founded_year,
               d.student_count, d.tuition_info, d.ranking
        FROM universities u
        LEFT JOIN university_details d ON u.id = d.university_id
        WHERE 1=1
    '''
    params = []
    if q:
        sql += ' AND u.name LIKE ?'
        params.append(f'%{q}%')
    if country:
        sql += ' AND u.country = ?'
        params.append(country)

    rows = db.execute(sql, params).fetchall()
    result = []
    for r in rows:
        uni = dict(r)
        uni['fields'] = [row[0] for row in db.execute(
            'SELECT field_name FROM fields_of_study WHERE university_id=?', (r['id'],))]
        uni['languages'] = [row[0] for row in db.execute(
            'SELECT language_name FROM languages WHERE university_id=?', (r['id'],))]
        result.append(uni)

    return jsonify(result)

# --- DÉTAIL D'UNE UNIVERSITÉ ---
@app.route('/api/universities/<int:uni_id>')
def get_university(uni_id):
    db  = get_db()
    row = db.execute('''
        SELECT u.*, d.description, d.website, d.founded_year,
               d.student_count, d.tuition_info, d.ranking
        FROM universities u
        LEFT JOIN university_details d ON u.id = d.university_id
        WHERE u.id = ?
    ''', (uni_id,)).fetchone()

    if not row:
        return jsonify({'error': 'Non trouvé'}), 404

    uni = dict(row)
    uni['fields'] = [r[0] for r in db.execute(
        'SELECT field_name FROM fields_of_study WHERE university_id=?', (uni_id,))]
    uni['languages'] = [r[0] for r in db.execute(
        'SELECT language_name FROM languages WHERE university_id=?', (uni_id,))]

    return jsonify(uni)

# --- INSCRIPTION ---
@app.route('/api/register', methods=['POST'])
def register():
    data  = request.json
    email = data.get('email', '').strip()
    pwd   = data.get('password', '')

    if not email or not pwd:
        return jsonify({'error': 'Email et mot de passe requis'}), 400

    pwd_hash = hashlib.sha256(pwd.encode()).hexdigest()
    db = get_db()
    try:
        db.execute(
            'INSERT INTO users (email, password_hash) VALUES (?, ?)',
            (email, pwd_hash))
        db.commit()
        return jsonify({'success': True, 'message': 'Compte créé !'})
    except:
        return jsonify({'error': 'Cet email est déjà utilisé'}), 400

# --- CONNEXION ---
@app.route('/api/login', methods=['POST'])
def login():
    data     = request.json
    email    = data.get('email', '').strip()
    pwd_hash = hashlib.sha256(data.get('password', '').encode()).hexdigest()
    db       = get_db()

    user = db.execute(
        'SELECT * FROM users WHERE email=? AND password_hash=?',
        (email, pwd_hash)).fetchone()

    if user:
        session['user_id'] = user['id']
        session['email']   = user['email']
        return jsonify({'success': True, 'email': user['email']})

    return jsonify({'error': 'Email ou mot de passe incorrect'}), 401

# --- DÉCONNEXION ---
@app.route('/api/logout')
def logout():
    session.clear()
    return jsonify({'success': True})

# --- UTILISATEUR CONNECTÉ ---
@app.route('/api/me')
def me():
    if 'user_id' not in session:
        return jsonify({'logged_in': False})
    return jsonify({'logged_in': True, 'email': session['email']})

# --- FAVORIS ---
@app.route('/api/favorites', methods=['GET'])
def get_favorites():
    if 'user_id' not in session:
        return jsonify({'error': 'Non connecté'}), 401
    db  = get_db()
    uid = session['user_id']
    rows = db.execute('''
        SELECT u.id, u.name, u.city, u.country
        FROM universities u
        JOIN favorites f ON u.id = f.university_id
        WHERE f.user_id = ?
    ''', (uid,)).fetchall()
    return jsonify([dict(r) for r in rows])

@app.route('/api/favorites', methods=['POST'])
def add_favorite():
    if 'user_id' not in session:
        return jsonify({'error': 'Non connecté'}), 401
    uni_id = request.json.get('university_id')
    db     = get_db()
    db.execute('INSERT OR IGNORE INTO favorites VALUES (?, ?)',
               (session['user_id'], uni_id))
    db.commit()
    return jsonify({'success': True})

@app.route('/api/favorites/<int:uni_id>', methods=['DELETE'])
def remove_favorite(uni_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Non connecté'}), 401
    db = get_db()
    db.execute('DELETE FROM favorites WHERE user_id=? AND university_id=?',
               (session['user_id'], uni_id))
    db.commit()
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True)