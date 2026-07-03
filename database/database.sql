-- =====================================================================
-- 1. CRÉATION DE LA BASE DE DONNÉES ET UTILISATION
-- =====================================================================
CREATE DATABASE IF NOT EXISTS db_ifri_R_mentorlink
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE db_ifri_R_mentorlink;

-- =====================================================================
-- 2. CRÉATION DES TABLES
-- =====================================================================

-- Table principale contenant les informations de base des mentors
CREATE TABLE mentors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    filiere VARCHAR(50) NOT NULL, -- Ex: 'GL', 'IA', 'SE&IoT'
    niveau VARCHAR(50) NOT NULL,  -- Ex: 'Licence 2', 'Licence 3'
    format_mentorat ENUM('Présentiel', 'En ligne', 'Les deux') NOT NULL
) ENGINE=InnoDB;

-- Table des compétences / matières disponibles à l'IFRI
CREATE TABLE competences (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom_matiere VARCHAR(100) NOT NULL UNIQUE
) ENGINE=InnoDB;

-- Table de jointure (Relation Plus-à-Plus) entre Mentors et Compétences
CREATE TABLE mentor_competences (
    mentor_id INT,
    competence_id INT,
    PRIMARY KEY (mentor_id, competence_id),
    FOREIGN KEY (mentor_id) REFERENCES mentors(id) ON DELETE CASCADE,
    FOREIGN KEY (competence_id) REFERENCES competences(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Table des disponibilités horaires des mentors
CREATE TABLE disponibilites (
    id INT AUTO_INCREMENT PRIMARY KEY,
    mentor_id INT,
    jour VARCHAR(15) NOT NULL,       -- Ex: 'Lundi', 'Mardi', 'Samedi'
    heure_debut TIME NOT NULL,       -- Ex: '08:00:00'
    heure_fin TIME NOT NULL,         -- Ex: '12:00:00'
    FOREIGN KEY (mentor_id) REFERENCES mentors(id) ON DELETE CASCADE
) ENGINE=InnoDB;


-- =====================================================================
-- 3. JEU D'ESSAI (Insertion d'au moins 03 mentors requis)
-- =====================================================================

-- Insertion de quelques matières clés du programme
INSERT INTO competences (nom_matiere) VALUES 
('Algorithmique'),
('Base de données'),
('Python'),
('Réseaux informatiques'),
('Architecture des ordinateurs');

-- Insertion des 3 mentors avec leurs filières, niveaux et formats
INSERT INTO mentors (nom, filiere, niveau, format_mentorat) VALUES 
('Jean DOBOSSOU', 'GL', 'Licence 3', 'Les deux'),
('Alice SOGLO', 'IA', 'Licence 2', 'En ligne'),
('Marc TOSSOU', 'SE&IoT', 'Licence 3', 'Présentiel');

-- Association des matières aux mentors (Table de jointure)
-- Jean (ID 1) -> Algorithmique (ID 1) et Python (ID 3)
INSERT INTO mentor_competences (mentor_id, competence_id) VALUES (1, 1), (1, 3);
-- Alice (ID 2) -> Base de données (ID 2) et Python (ID 3)
INSERT INTO mentor_competences (mentor_id, competence_id) VALUES (2, 2), (2, 3);
-- Marc (ID 3) -> Réseaux informatiques (ID 4) et Architecture (ID 5)
INSERT INTO mentor_competences (mentor_id, competence_id) VALUES (3, 4), (3, 5);

-- Ajout des plages horaires disponibles pour chaque mentor
INSERT INTO disponibilites (mentor_id, jour, heure_debut, heure_fin) VALUES 
(1, 'Lundi', '14:00:00', '17:00:00'), -- Jean est dispo le lundi après-midi
(2, 'Mercredi', '08:00:00', '12:00:00'), -- Alice est dispo le mercredi matin
(3, 'Vendredi', '10:00:00', '13:00:00'); -- Marc est dispo le vendredi en fin de matinée