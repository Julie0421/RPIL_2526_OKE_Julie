from flask import Flask, render_template, request, jsonify
import pymysql
import pymysql.cursors
from datetime import datetime, timedelta

print("LE SERVEUR DEMARRE")
app = Flask(__name__)

# Configuration de la connexion avec PyMySQL
def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",  # Laisse vide si tu es sur XAMPP, ou mets ton mot de passe si tu as gardé MySQL Installer
        database="db_ifri_R_mentorlink",
        cursorclass=pymysql.cursors.DictCursor, # Permet d'accéder aux colonnes par leur nom : row['nom']
        autocommit=True
    )

# 1 _La recherche du mentor et compatibilités
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/rechercher', methods=['POST'])
def rechercher():
    matiere_recherchee = request.form.get('matiere', '').strip()
    heure_souhaitee_str = request.form.get('heure') # Format 'HH:MM'
    filiere_optionnelle = request.form.get('filiere')

    if not matiere_recherchee or not heure_souhaitee_str:
        return jsonify([])
 
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:

            # 2 _Le premier filtrage par la Base de Données (SQL)
            # Requête SQL pour récupérer les mentors, leurs matières et leurs plages horaires
            query = """
                SELECT m.id, m.nom, m.filiere, m.format_mentorat,
                       GROUP_CONCAT(DISTINCT c.nom_matiere SEPARATOR ', ') AS matieres,
                       d.jour, d.heure_debut, d.heure_fin
                FROM mentors m
                JOIN mentor_competences mc ON m.id = mc.mentor_id
                JOIN competences c ON mc.competence_id = c.id
                JOIN disponibilites d ON m.id = d.mentor_id
                WHERE c.nom_matiere LIKE %s
            """
            params = [f"%{matiere_recherchee}%"]

            if filiere_optionnelle:
                query += " AND m.filiere = %s"
                params.append(filiere_optionnelle)

            query += " GROUP BY m.id, d.id"
            cursor.execute(query, params)
            resultats_bruts = cursor.fetchall()
    finally:
        conn.close()

    mentors_compatibles = []
    
    # Conversion de l'heure recherchée en objet time pour les calculs
    heure_souhaitee = datetime.strptime(heure_souhaitee_str, "%H:%M").time()

    for row in resultats_bruts:
        # PyMySQL convertit automatiquement les colonnes TIME en objets datetime.timedelta
        # On les transforme en objets time pour la comparaison
        td_debut = row['heure_debut']
        td_fin = row['heure_fin']
        
        h_debut = (datetime.min + td_debut).time() if isinstance(td_debut, timedelta) else td_debut
        h_fin = (datetime.min + td_fin).time() if isinstance(td_fin, timedelta) else td_fin

        # Algorithme de Tolérance horaire : ± 1 heure
        dt_debut_tol = datetime.combine(datetime.today(), h_debut) - timedelta(hours=1)
        dt_fin_tol = datetime.combine(datetime.today(), h_fin) + timedelta(hours=1)
        
        # On passe en datetime complet pour éviter les bugs si ça déborde sur le jour précédent/suivant
        dt_souhaitee = datetime.combine(datetime.today(), heure_souhaitee)

        if dt_debut_tol <= dt_souhaitee <= dt_fin_tol:
            # Calcul du score de compatibilité simple
            score = 50
            # Si l'heure souhaitée est PILE dans le créneau du mentor (sans utiliser la tolérance)
            if h_debut <= heure_souhaitee <= h_fin:
                score += 30
            # Si la filière demandée correspond exactement
            if filiere_optionnelle and row['filiere'] == filiere_optionnelle:
                score += 20

            # Formatage propre des heures pour l'affichage (ex: "14:00")
            h_debut_str = h_debut.strftime("%H:%M")
            h_fin_str = h_fin.strftime("%H:%M")

            mentors_compatibles.append({
                "nom": row['nom'],
                "matieres": row['matieres'],  
                "dispo": f"{row['jour']} de {h_debut_str} à {h_fin_str}",
                "format": row['format_mentorat'],
                "score": f"{score}%"
            })

    # Tri des mentors du meilleur score au moins bon
    mentors_compatibles = sorted(mentors_compatibles, key=lambda x: x['score'], reverse=True)

    return jsonify(mentors_compatibles)

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True, port=5000)