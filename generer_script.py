import os      # Pour vérifier si un fichier .txt existe déjà sur le disque
import subprocess  # Pour pouvoir lancer le script shell expore_cotation.sh si besoin
import sys     # Pour lire les paramètres passés quand on lance generer_script.py

# =====================================================================
# 1. RÉCUPÉRATION DES PARAMÈTRES (ce qui change d'un graphique à l'autre)
# =====================================================================
# Exemple de commande :
# python3 generer_script.py base100 2026-12-01 2026-12-16 Airbus:cotation_Airbus.txt Vinci:cotation_Vinci.txt

# Mode d'affichage : "brut" (euros), "base100" (indice à 100 au début) ou "log"
mode = sys.argv[1].lower() if len(sys.argv) > 1 else "base100"

# Période de dates (utilisée pour le titre du graphique et l'export éventuel)
date_debut = sys.argv[2] if len(sys.argv) > 2 else "2026-12-01"
date_fin = sys.argv[3] if len(sys.argv) > 3 else "2026-12-16"

# Liste des actions et de leurs fichiers .txt, ex. ["Airbus:cotation_Airbus.txt", "Vinci:cotation_Vinci.txt"]
specs = sys.argv[4:] if len(sys.argv) > 4 else [
    "Airbus:cotation_Airbus.txt",
    "Vinci:cotation_Vinci.txt",
]

# Sécurité : on vérifie que le mode demandé est bien connu
if mode not in {"brut", "base100", "log"}:
    print("Erreur : mode inconnu. Choisis 'brut', 'base100' ou 'log'.")
    sys.exit(1)

# On transforme chaque texte "NomAction:fichier.txt" en un couple (nom_action, fichier_txt)
series = []
for element in specs:
    if ":" not in element:
        print(f"Attention : '{element}' ne contient pas ':' et sera ignoré.")
        continue
    nom_action, fichier_txt = element.split(":", 1)
    series.append((nom_action, fichier_txt))

if not series:
    print("Erreur : aucune action valide fournie.")
    sys.exit(1)

# =====================================================================
# 2. VÉRIFICATION / EXPORT DES FICHIERS .TXT VIA LE SCRIPT SHELL
# =====================================================================
# Si un fichier .txt n'existe pas encore, on appelle expore_cotation.sh pour le créer
for nom_action, fichier_txt in series:
    if not os.path.exists(fichier_txt):
        print(f"Fichier '{fichier_txt}' absent -> export via expore_cotation.sh pour {nom_action}...")
        subprocess.run(
            ["./expore_cotation.sh", nom_action, date_debut, date_fin, fichier_txt],
            check=False,
        )

# =====================================================================
# 3. CONSTRUCTION DU PROGRAMME PYTHON GÉNÉRÉ (ce qui ne change pas + paramètres)
# =====================================================================
# Nom du nouveau fichier Python que ce programme va créer
nom_script_genere = "afficher_graphique_genere.py"

# Nom de l'image PNG que le script généré produira quand on l'exécutera
nom_image_png = f"graphique_{mode}.png"

# Titre personnalisé avec les dates et le mode choisis
titre_graphique = f"Comparaison ({date_debut} au {date_fin}) - mode {mode}"

# repr(...) transforme une variable Python (texte ou liste) en une écriture Python valide
# Exemple : repr(["Airbus"]) produit "['Airbus']" directement utilisable dans un .py
series_en_code = repr(series)
mode_en_code = repr(mode)
titre_en_code = repr(titre_graphique)
image_en_code = repr(nom_image_png)

# On assemble le contenu complet du futur fichier Python
lignes_code = [
    "# Fichier généré automatiquement par generer_script.py",
    "# Tu peux exécuter ce fichier directement avec : python3 afficher_graphique_genere.py",
    "",
    "import matplotlib.pyplot as plt",
    "",
    "# --- Paramètres injectés automatiquement ---",
    f"MODE = {mode_en_code}",
    f"SERIES = {series_en_code}",
    f"TITRE = {titre_en_code}",
    f"FICHIER_PNG = {image_en_code}",
    "",
    "# --- Partie fixe : lecture d'un fichier .txt (date + cours en float) ---",
    "def lire_cotation(chemin_txt):",
    "    dates = []",
    "    valeurs = []",
    "    with open(chemin_txt, 'r', encoding='utf-8') as f:",
    "        for ligne in f:",
    "            ligne = ligne.strip()",
    "            if not ligne:",
    "                continue",
    "            colonnes = ligne.split('\\t')",
    "            if len(colonnes) >= 2:",
    "                dates.append(colonnes[0])",
    "                valeurs.append(float(colonnes[1].replace(',', '.')))",
    "    return dates, valeurs",
    "",
    "# --- Partie fixe : tracé de toutes les courbes ---",
    "plt.figure(figsize=(9, 5))",
    "",
    "for nom_action, chemin_txt in SERIES:",
    "    dates, valeurs = lire_cotation(chemin_txt)",
    "    if not valeurs:",
    "        print(f'Aucune valeur trouvée dans {chemin_txt} pour {nom_action}')",
    "        continue",
    "",
    "    if MODE == 'base100' and valeurs[0] != 0:",
    "        # Ramène chaque cours à un indice où le 1er jour vaut 100",
    "        y = [(v / valeurs[0]) * 100 for v in valeurs]",
    "        leg = f'{nom_action} (base 100)'",
    "    else:",
    "        y = valeurs",
    "        leg = nom_action",
    "",
    "    plt.plot(dates, y, marker='o', linestyle='-', label=leg)",
    "",
    "# --- Partie fixe : réglage des axes et de l'échelle ---",
    "if MODE == 'base100':",
    "    plt.ylabel('Indice (Base 100 = 1er relevé)')",
    "elif MODE == 'log':",
    "    plt.yscale('log')",
    "    plt.ylabel('Dernier cours (€, échelle log)')",
    "else:",
    "    plt.ylabel('Dernier cours (€)')",
    "",
    "plt.title(TITRE)",
    "plt.xlabel('Date')",
    "plt.xticks(rotation=30)",
    "plt.legend()",
    "plt.grid(True)",
    "plt.tight_layout()",
    "",
    "# --- Partie fixe : sauvegarde et affichage ---",
    "plt.savefig(FICHIER_PNG, dpi=150, bbox_inches='tight')",
    "print('Image enregistrée sous :', FICHIER_PNG)",
    "plt.show()",
]

# On joint toutes les lignes avec un retour à la ligne et on écrit le fichier .py
with open(nom_script_genere, "w", encoding="utf-8") as fichier_sortie:
    fichier_sortie.write("\n".join(lignes_code) + "\n")

print(f"Succès ! Le script '{nom_script_genere}' a été généré.")
print(f"Lance maintenant : python3 {nom_script_genere}")