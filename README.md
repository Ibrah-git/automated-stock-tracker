# Automated Stock Tracker — CAC 40 Data Pipeline

![Linux](https://img.shields.io/badge/OS-Linux%20%2F%20WSL-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Bash](https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnu-bash&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/Database-MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Viz-Matplotlib-11557c?style=for-the-badge)

Pipeline ETL (*Extract, Transform, Load*) automatisé sous Linux permettant de collecter, nettoyer, historiser et analyser les cotations boursières de l'indice **CAC 40**. Ce projet met en œuvre l'automatisation système via `cron`, la gestion sécurisée d'une base relationnelle **MySQL** et la visualisation comparative en **Python**.

---

## Sommaire

1. [Architecture du pipeline](#-architecture-du-pipeline)
2. [Fonctionnalités principales](#-fonctionnalités-principales)
3. [Structure du dépôt](#-structure-du-dépôt)
4. [Prérequis et installation](#-prérequis-et-installation)
5. [Configuration sécurisée (MySQL)](#-configuration-sécurisée-mysql)
6. [Utilisation](#-utilisation)
7. [Automatisation avec Cron](#-automatisation-avec-cron)
8. [Visualisations générées](#-visualisations-générées)
9. [Améliorations futures](#-améliorations-futures)

---

## Architecture du pipeline

```text
[ ABC Bourse (HTML) ]
        │
        ▼  (1) Collecte HTTP : wget via script.sh
[ abc.html ]
        │
        ▼  (2) Nettoyage HTML → Texte : enleveBALISE.py
[ abc.txt ]
        │
        ▼  (3) Parsing & Génération SQL : LitabcSQL.py
[ insertion.sql ]
        │
        ▼  (4) Chargement & Requêtes : MySQL (via ~/.my.cnf)
[ Base de données `bourse` ]
        │
        ├─► Export filtré par action et dates : expore_cotation.sh
        └─► Visualisation & Comparaison : tracer_courbe.py / comparer_action.py


