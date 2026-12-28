# GestBiblio 📚

## 1. Présentation du projet

**GestBiblio** est une application de gestion de bibliothèque scolaire développée en Python dans le cadre d'un projet collaboratif.

Elle permet de faciliter la gestion des livres, des membres et des emprunts au sein d'une bibliothèque. L'application fonctionne dans un terminal et utilise des fichiers JSON pour enregistrer les informations de manière persistante.

L'objectif est de proposer une solution simple, organisée et facile à utiliser, tout en mettant en pratique les notions de programmation Python, de gestion des données et de travail collaboratif avec Git et GitHub.

## 2. Objectifs du projet

Le projet vise à :

- Automatiser la gestion des livres d'une bibliothèque.
- Enregistrer et gérer les membres.
- Suivre les emprunts et les retours de livres.
- Identifier les retards de restitution.
- Produire des statistiques sur l'activité de la bibliothèque.
- Mettre en pratique le développement collaboratif.

## 3. Fonctionnalités principales

### 📖 Gestion des livres

- Ajouter un nouveau livre.
- Afficher la liste des livres.
- Rechercher un livre par titre ou auteur.
- Modifier les informations d'un livre.
- Supprimer un livre lorsque les conditions le permettent.
- Suivre le nombre d'exemplaires disponibles.

### 👥 Gestion des membres

- Enregistrer un nouveau membre.
- Afficher la liste des membres.
- Rechercher un membre.
- Modifier ses informations.
- Désinscrire un membre sous certaines conditions.

### 📅 Gestion des emprunts

- Enregistrer un emprunt.
- Vérifier la disponibilité d'un livre.
- Limiter le nombre d'emprunts simultanés.
- Enregistrer le retour d'un livre.
- Identifier les emprunts en retard.

### 📊 Gestion des statistiques

- Identifier les livres les plus empruntés.
- Identifier les membres les plus actifs.
- Calculer le taux d'occupation des livres.

## 4. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| JSON | Stockage des données |
| Git | Gestion des versions |
| GitHub | Collaboration et hébergement du code |
| Unittest | Tests automatisés |

Aucune bibliothèque Python externe n'est nécessaire pour exécuter la version actuelle du projet.

## 5. Organisation du projet

```text
GestBiblio/
│
├── data/
│   ├── livres.json
│   ├── membres.json
│   └── emprunts.json
│
├── docs/
│   └── charte
│
├── src/
│   ├── main.py
│   ├── stockage.py
│   ├── livres.py
│   ├── membres.py
│   ├── emprunts.py
│   └── stats.py
│
├── tests/
│   ├── test_livre.py
│   ├── test_membres.py
│   ├── test_emprunts.py
│   └── test_stats.py
│
├── .gitignore
└── README.md
```

### Rôle des dossiers et fichiers

- **data/** : contient les fichiers JSON dans lesquels les informations de la bibliothèque sont enregistrées.
- **docs/** : contient la charte du projet, qui définit les règles de collaboration et d'organisation de l'équipe.
- **src/** : contient les fichiers Python qui constituent le programme.
- **tests/** : contient les tests permettant de vérifier le fonctionnement des différentes fonctionnalités.
- **README.md** : présente le projet et explique comment l'utiliser.
- **.gitignore** : indique à Git les fichiers qui ne doivent pas être suivis.

### Rôle des fichiers Python

| Fichier | Responsabilité |
|---|---|
| main.py | Afficher le menu principal et accéder aux différents modules |
| stockage.py | Charger, enregistrer et gérer les données JSON |
| livres.py | Gérer les livres |
| membres.py | Gérer les membres |
| emprunts.py | Gérer les emprunts et les retours |
| stats.py | Calculer et afficher les statistiques |

## 6. Organisation des données JSON

Les données sont enregistrées dans trois fichiers :

- `livres.json` : informations sur les livres.
- `membres.json` : informations sur les membres.
- `emprunts.json` : historique et informations sur les emprunts.

Au départ, les fichiers peuvent contenir une liste vide :

```json
[]
```

Lorsque l'utilisateur ajoute des livres, des membres ou des emprunts à travers l'application, les informations sont enregistrées automatiquement.

Les données restent ainsi disponibles après la fermeture du programme.

## 7. Installation et exécution

### Prérequis

- Python 3 installé sur l'ordinateur.
- Git installé pour récupérer le projet.

### Étape 1 : Cloner le dépôt

```bash
git clone https://github.com/RayanLoue/GestBiblio.git
```

### Étape 2 : Accéder au dossier

```bash
cd GestBiblio
```

### Étape 3 : Lancer l'application

```bash
python src/main.py
```

Le menu principal s'affiche et permet d'accéder aux différentes fonctionnalités.

## 8. Exécution des tests

Pour vérifier le fonctionnement du programme, exécuter la commande suivante depuis la racine du projet :

```bash
python -m unittest discover -s tests -v
```

Cette commande lance les tests automatisés présents dans le dossier `tests/`.

## 9. Règles de gestion

Le fonctionnement de l'application repose notamment sur les règles suivantes :

- Un livre doit être enregistré avant de pouvoir être emprunté.
- Un membre doit être enregistré pour effectuer un emprunt.
- Un emprunt n'est possible que si un exemplaire est disponible.
- Un membre ne peut pas avoir plus de **3 emprunts simultanés**.
- La durée normale d'un emprunt est de **14 jours**.
- Un livre ayant un emprunt actif ne peut pas être supprimé.
- Un membre ayant un emprunt actif ne peut pas être désinscrit.

## 10. Répartition du travail

Le projet est réalisé par une équipe de quatre étudiants.

| Membre | Module attribué | Responsabilités |
|---|---|---|
| Fatim | Gestion des livres | Développement de `livres.py` et tests Membres |
| Steve | Gestion des membres | Développement de `membres.py` et tests livres|
| Lamine | Statistiques | Développement de `stats.py` et tests des emprunts |
| Tariq | Gestion des emprunts | Développement de `emprunts.py` et tests des statistiques |

Chaque membre est responsable du développement, des tests et de la vérification de son module. L'intégration est réalisée collectivement afin d'assurer la cohérence de l'application.

**Tableau Trello :** https://trello.com/b/a48xDmUp/gestbiblio

**Version finale :** [v1.0](https://github.com/RayanLoue/GestBiblio/releases/tag/v1.0)

## 11. Améliorations possibles

Plusieurs évolutions pourront être envisagées :

- Ajouter une interface graphique.
- Mettre en place un système d'authentification.
- Ajouter une recherche plus avancée.
- Améliorer les rapports statistiques.
- Ajouter une sauvegarde automatique des données.

## 12. Conclusion

GestBiblio est un projet collaboratif qui vise à simplifier la gestion d'une bibliothèque scolaire.

À travers sa réalisation, les membres de l'équipe mettent en pratique leurs connaissances en Python, en gestion de données, en tests logiciels et en développement collaboratif.

Le projet constitue également une occasion de développer des compétences en organisation, en communication et en gestion de versions avec Git et GitHub.

---

**Dépôt GitHub :** [RayanLoue/GestBiblio](https://github.com/RayanLoue/GestBiblio)
