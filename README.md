<div align="center">

# Automated Stock Tracker
### Pipeline ETL automatisé pour l'analyse et le suivi du CAC 40

<p>
  <img src="https://img.shields.io/badge/OS-Linux%20%2F%20WSL-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux">
  <img src="https://img.shields.io/badge/Shell-Bash-4EAA25?style=for-the-badge&logo=gnu-bash&logoColor=white" alt="Bash">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Database-MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/Viz-Matplotlib-11557c?style=for-the-badge" alt="Matplotlib">
</p>

<p>
  <a href="#-aperçu--architecture">Architecture</a> •
  <a href="#-structure-du-dépôt">Structure</a> •
  <a href="#-initialisation--configuration">Installation</a> •
  <a href="#-utilisation">Usage</a> •
  <a href="#-auteur">Auteur</a>
</p>

</div>

---

## Aperçu & Architecture

Pipeline ETL (*Extract, Transform, Load*) automatisé sous Linux permettant de collecter, nettoyer, historiser et analyser les cotations boursières de l'indice **CAC 40**. Ce projet met en œuvre l'automatisation système via `cron`, la gestion sécurisée d'une base relationnelle **MySQL** et la visualisation comparative en **Python**.

| Étape | Composant | Rôle |
| :--- | :--- | :--- |
| **1. Extract** | `script.sh` (`wget`) | Récupération de la page HTML des cotations (ABC Bourse) |
| **2. Transform** | `enleveBALISE.py` / `LitabcSQL.py` | Nettoyage HTML et génération des requêtes SQL (`insertion.sql`) |
| **3. Load** | MySQL (`~/.my.cnf`) | Stockage sécurisé dans la base `bourse` et requêtes d'analyse |
| **4. Export & Viz** | `expore_cotation.sh` / Matplotlib | Export filtré par action/dates et graphiques comparatifs |

```text
  [ ABC Bourse (HTML) ]
            │
            ▼  script.sh (wget)
      [ abc.html ]
            │
            ▼  enleveBALISE.py
       [ abc.txt ]
            │
            ▼  LitabcSQL.py
    [ insertion.sql ]
            │
            ▼  MySQL (via ~/.my.cnf)
  [ Base de données `bourse` ]
            ├──► expore_cotation.sh   (export filtré par action et dates)
            └──► tracer_courbe.py / comparer_action.py (brut, base 100, log)
```

---

## Structure du dépôt

```text
automated-stock-tracker/
├── script.sh                     # Orchestrateur principal (collecte -> SQL -> requêtes)
├── expore_cotation.sh            # Export SQL filtré par action et plage de dates
├── enleveBALISE.py               # Nettoyage des balises HTML -> texte brut
├── LitabcSQL.py                  # Parsing des données et génération de insertion.sql
├── lire_cotation.py              # Lecture et affichage des fichiers exportés
├── tracer_courbe.py              # Tracé de courbe individuelle d'une action
├── comparer_action.py            # Comparaison multi-actions (brut, base 100, log)
├── afficher_graphique_genere.py  # Affichage des graphiques générés
├── generer_script.py             # Script utilitaire de génération
├── .gitignore                    # Exclusion des logs, fichiers temporaires et exports
└── README.md                     # Documentation du projet
```

---

## Initialisation & Configuration

### Prérequis
`Linux / WSL` · `Bash` · `Cron` · `wget` · `MySQL` · `Python 3` · `matplotlib`

### Installation

```bash
git clone [https://github.com/Ibrah-git/automated-stock-tracker.git](https://github.com/Ibrah-git/automated-stock-tracker.git)
cd automated-stock-tracker
pip install matplotlib
chmod +x script.sh expore_cotation.sh
```

### Sécurité MySQL (`~/.my.cnf`)

Pour éviter tout identifiant en clair dans le dépôt, créez le fichier de configuration hors du projet :

```bash
cat << 'EOF' > ~/.my.cnf
[client]
user=votre_utilisateur_mysql
password=votre_mot_de_passe_mysql
host=localhost
EOF

chmod 600 ~/.my.cnf
```

---

## Utilisation

```bash
# 1. Exécuter le pipeline complet
./script.sh

# 2. Exporter l'historique d'une action sur une période
./expore_cotation.sh "Airbus" "2026-12-17" "2026-12-19"

# 3. Générer et afficher les graphiques comparatifs
python3 comparer_action.py
python3 afficher_graphique_genere.py
```

<details>
<summary><b>Automatisation périodique avec Cron</b></summary>

<br>

Ajoutez cette ligne via `crontab -e` pour exécuter le pipeline toutes les 30 minutes :

```cron
*/30 * * * * /home/utilisateur/automated-stock-tracker/script.sh >> /home/utilisateur/automated-stock-tracker/cron.log 2>&1
```

> Les fichiers journaux (`*.log`), fichiers temporaires (`abc.html`, `abc.txt`, `insertion.sql`), exports et images générées sont ignorés automatiquement par `.gitignore`.

</details>

---

## Auteur

| Nom | Profil GitHub |
| :--- | :--- |
| **Ibrahim Traore** | [![GitHub](https://img.shields.io/badge/Ibrah--git-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Ibrah-git) |
