# IFRI MentorLink 🎓🚀
> **Plateforme de matching rapide pour le tutorat d'urgence à l'IFRI**

Ce projet est une application web conçue pour mettre en relation rapide les étudiants de l'IFRI en difficulté avec des mentors disponibles. Pour garantir une assistance immédiate sur le campus, **l'application ne nécessite aucune authentification**.

---

## 🧬 Fonctionnement de l'Algorithme

L'application utilise un système de calcul de pertinence basé sur trois critères (Matière, Heure, Filière) pour classer les mentors avec un score sur **100%**.

1. **La Tolérance Horaire (± 1 heure) :** L'algorithme élargit automatiquement la disponibilité d'un mentor d'une heure en amont et en aval. Cela permet de proposer un mentor même si la demande de l'étudiant dépasse légèrement son horaire officiel.
2. **Le Barème de Score :**
   * **50% (Score de base) :** La matière correspond et l'heure demandée entre dans la plage horaire élargie du mentor.
   * **+30% (Bonus Horaire) :** L'heure demandée est incluse dans la plage horaire réelle (sans avoir besoin de la tolérance).
   * **+20% (Bonus Filière) :** La filière de l'étudiant (si renseignée) correspond exactement à celle du mentor.

---

## 🗄️ Données disponibles pour les Tests

Trois profils de mentors sont enregistrés en base de données pour effectuer les démonstrations :

| Mentor | Filière | Compétences Enseignées | Plage Horaire Réelle |
|:---|:---|:---|:---|
| **Alice SOGLO** | IA | Base de données, Python | Mercredi : **08h00 à 12h00** |
| **Jean DOBOSSOU** | GL | Algorithmique, Python | Lundi : **14h00 à 17h00** |
| **Marc TOSSOU** | SE&IoT | Réseaux informatiques, Architecture | Vendredi : **10h00 à 13h00** |

### Scénarios à tester devant le jury :
* **Cas du 100% Match :** Rechercher `Python` à `10:30` en choisissant la filière `IA`. -> *Alice SOGLO s'affiche en premier à 100%*.
* **Cas de la tolérance horaire :** Rechercher `Algorithmique` à `17:45` (toutes filières). -> *Jean DOBOSSOU s'affiche à 50% car l'heure est captée grâce à la marge de tolérance*.

---

## 🚀 Lancement de l'Application

### 1. Préparation de la Base de Données
1. Démarre les modules **Apache** et **MySQL** sur ton panneau de contrôle (XAMPP ou Laragon).
2. Accède à `http://localhost/phpmyadmin/` et crée une base de données nommée `db_ifri_mentorlink`.
3. Importe le fichier `schema.sql` dans cette base.

### 2. Installation des Dépendances
Ouvre ton terminal dans le dossier du projet et installe les bibliothèques requises :
```bash
pip install Flask PyMySQL