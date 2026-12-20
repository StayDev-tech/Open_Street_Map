"""UniMap : serveur Flask qui affiche la carte des universités.

La connexion des utilisateurs est gérée par l'application Java (Eclipse).
Après une connexion réussie, Java redirige vers /auth avec un jeton signé.
"""
import hashlib
import hmac
import sqlite3
import time

from flask import Flask, g, jsonify, redirect, render_template, request, session

import config

config.check_secrets()

app = Flask(__name__)
app.secret_key = config.SECRET_KEY


# --- BASE DE DONNÉES ---
def get_db():
    """Ouvre une connexion SQLite par requête (row['name'] fonctionne)."""
    if 'db' not in g:
        g.db = sqlite3.connect(config.DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exc):
    db = g.pop('db', None)
    if db is not None:
        db.close()


def current_user():
    return session.get('username')


def add_fields_and_languages(db, uni):
    uni['fields'] = [r[0] for r in db.execute(
        'SELECT field_name FROM fields_of_study WHERE university_id=?', (uni['id'],))]
    uni['languages'] = [r[0] for r in db.execute(
        'SELECT language_name FROM languages WHERE university_id=?', (uni['id'],))]
    return uni


# --- PAGE PRINCIPALE ---
@app.route('/')
def index():
    return render_template('index.html', java_url=config.JAVA_URL)


# --- CONNEXION DEPUIS JAVA ---
def token_is_valid(username, exp, sig):
    """Vérifie le jeton créé par TokenUtil.java : HMAC-SHA256 de 'username|exp'."""
    if not username or not exp.isdigit() or not sig:
        return False
    if int(exp) < time.time() or int(exp) > time.time() + config.TOKEN_MAX_AGE:
        return False
    payload  = f'{username}|{exp}'.encode('utf-8')
    expected = hmac.new(config.SHARED_SECRET.encode('utf-8'), payload,
                        hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, sig)


@app.route('/auth')
def auth_from_java():
    username = request.args.get('user', '')
    exp      = request.args.get('exp', '')
    sig      = request.args.get('sig', '')

    if not token_is_valid(username, exp, sig):
        return redirect(f'{config.JAVA_URL}/Login_pg.jsp')

    session.clear()
    session['username'] = username
    return redirect('/')


@app.route('/api/logout')
def logout():
    session.clear()
    return jsonify({'success': True})


@app.route('/api/me')
def me():
    if not current_user():
        return jsonify({'logged_in': False})
    return jsonify({'logged_in': True, 'email': current_user()})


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
    return jsonify([add_fields_and_languages(db, dict(r)) for r in rows])


# --- DÉTAIL D'UNE UNIVERSITÉ ---
@app.route('/api/universities/<int:uni_id>')
def get_university(uni_id):
    db  = get_db()
    row = db.execute('''
        SELECT u.id, u.name, u.city, u.country, u.lat, u.lng,
               d.description, d.website, d.founded_year,
               d.student_count, d.tuition_info, d.ranking
        FROM universities u
        LEFT JOIN university_details d ON u.id = d.university_id
        WHERE u.id = ?
    ''', (uni_id,)).fetchone()

    if not row:
        return jsonify({'error': 'Non trouvé'}), 404
    return jsonify(add_fields_and_languages(db, dict(row)))


# --- FAVORIS ---
@app.route('/api/favorites', methods=['GET'])
def get_favorites():
    if not current_user():
        return jsonify({'error': 'Non connecté'}), 401
    rows = get_db().execute('''
        SELECT u.id, u.name, u.city, u.country
        FROM universities u
        JOIN favorites f ON u.id = f.university_id
        WHERE f.username = ?
    ''', (current_user(),)).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route('/api/favorites', methods=['POST'])
def add_favorite():
    if not current_user():
        return jsonify({'error': 'Non connecté'}), 401
    uni_id = (request.get_json(silent=True) or {}).get('university_id')
    if not isinstance(uni_id, int):
        return jsonify({'error': 'university_id manquant'}), 400
    db = get_db()
    db.execute('INSERT OR IGNORE INTO favorites (username, university_id) VALUES (?, ?)',
               (current_user(), uni_id))
    db.commit()
    return jsonify({'success': True})


@app.route('/api/favorites/<int:uni_id>', methods=['DELETE'])
def remove_favorite(uni_id):
    if not current_user():
        return jsonify({'error': 'Non connecté'}), 401
    db = get_db()
    db.execute('DELETE FROM favorites WHERE username=? AND university_id=?',
               (current_user(), uni_id))
    db.commit()
    return jsonify({'success': True})


if __name__ == '__main__':
    app.run(debug=True)
