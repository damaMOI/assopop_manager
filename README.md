# 🤝 AssoPop Manager

Application web de gestion pour associations d'aide sociale, développée avec Python et Streamlit.

## 🎯 Contexte

Ce projet a été développé dans le cadre d'un stage au Secours Populaire de Saint-Étienne. 
Il vise à moderniser la gestion quotidienne d'une association d'aide sociale grâce à des 
outils simples, accessibles aux bénévoles et adaptés aux besoins du terrain.

## ✨ Fonctionnalités

### 📦 Gestion des stocks BabyPop
- Suivi en temps réel des articles disponibles (couches, lait, accessoires bébé)
- Alertes automatiques de rupture de stock
- Visualisation graphique des quantités
- Export CSV des données

### 👥 Suivi des bénéficiaires
- Enregistrement anonymisé des passages
- Statistiques d'affluence par jour / semaine / mois
- Graphiques de répartition (motifs, composition familiale)
- Filtres et export CSV

### 📰 Journal interne IA
- Génération d'articles assistée par intelligence artificielle (API Anthropic Claude)
- 7 rubriques disponibles (vie de l'asso, BabyPop, témoignages, appel aux dons...)
- Choix du ton éditorial
- Export du journal complet en PDF

### 📊 Tableau de bord global
- Vue d'ensemble des stocks et de l'activité
- Alertes critiques centralisées
- Graphiques combinés en temps réel

## 🛠️ Stack technique

| Technologie | Usage |
|-------------|-------|
| Python 3.10+ | Langage principal |
| Streamlit | Interface web |
| Pandas | Gestion des données |
| Plotly | Visualisations graphiques |
| Anthropic API | Génération d'articles IA |
| ReportLab | Export PDF |
| SQLite/CSV | Stockage des données |

## 🚀 Installation

### 1. Cloner le projet
```bash
git clone https://github.com/ton-username/assopop-manager.git
cd assopop-manager
```

### 2. Créer un environnement virtuel
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Configurer la clé API
Crée un fichier `.env` 
### 5. Lancer l'application
```bash
streamlit run app.py
```

## 📁 Structure du projet

assopop_manager/
├── app.py                    # Point d'entrée principal
├── pages/
│   ├── 1_stocks.py           # Gestion des stocks BabyPop
│   ├── 2_beneficiaires.py    # Suivi des bénéficiaires
│   ├── 3_journal.py          # Journal interne IA
│   └── 4_statistiques.py     # Tableau de bord global
├── data/                     # Données CSV (ignoré par git)
├── .env                      # Clé API (ignoré par git)
├── .gitignore
├── requirements.txt
└── README.md

## 🔒 Confidentialité

Toutes les données des bénéficiaires sont **anonymisées** : aucun nom, prénom 
ou identifiant n'est enregistré. Seules des données statistiques agrégées 
(tranche d'âge, composition familiale, motif de visite) sont conservées.

## 👩‍💻 Auteure

Développé par MENGBA NKOA Damarice — Étudiante en informatique, spécialisation IA  


## 📄 Licence

Projet open source — libre d'utilisation pour toute association à but non lucratif.