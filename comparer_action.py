import sys  # Permet de récupérer les arguments écrits dans le terminal (sys.argv)
import matplotlib.pyplot as plt  # Bibliothèque pour tracer et enregistrer les graphiques


def lire_cotation(fichier_txt):
    """Lit un fichier .txt (date + valeur séparés par une tabulation)
    et renvoie deux listes : les dates (texte) et les valeurs (nombres float)."""
    dates = []
    valeurs = []

    # Ouvre le fichier en lecture ("r") avec encodage UTF-8
    with open(fichier_txt, "r", encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.strip()  # Supprime les espaces et retours à la ligne autour
            if not ligne:
                continue  # Ignore les lignes vides s'il y en a

            colonnes = ligne.split("\t")  # Coupe la ligne au niveau de la tabulation
            if len(colonnes) >= 2:
                dates.append(colonnes[0])  # 1re colonne = date (ex. '2026-12-16')
                # 2e colonne = cours : on remplace une éventuelle virgule par un point, puis on convertit en float
                valeurs.append(float(colonnes[1].replace(",", ".")))

    return dates, valeurs


# Vérifie qu'on a donné au moins le mode et une action (ex. : base100 Airbus:cotation_Airbus.txt)
if len(sys.argv) < 3:
    print(
        "Usage: python3 comparer_actions.py <brut|base100|log> <Action1:fichier1.txt> <Action2:fichier2.txt> ..."
    )
    sys.exit(1)  # Arrête le programme avec un code d'erreur

# sys.argv[0] est le nom du script ("comparer_actions.py")
# sys.argv[1] est le mode demandé (brut, base100 ou log)
mode = sys.argv[1].lower()

# sys.argv[2:] contient toutes les paires "NomAction:fichier.txt" passées après le mode
specs = sys.argv[2:]

# Vérifie que le mode choisi fait partie des modes autorisés
if mode not in {"brut", "base100", "log"}:
    print("Mode invalide. Choisis parmi : brut, base100, log")
    sys.exit(1)

# Crée une nouvelle figure matplotlib avec une largeur de 9 et une hauteur de 5
plt.figure(figsize=(9, 5))
courbes_tracees = 0  # Compteur pour savoir si au moins une courbe a bien été tracée

# Boucle sur chaque argument du type "Airbus:cotation_Airbus.txt"
for spec in specs:
    if ":" not in spec:
        print(f"Format ignoré '{spec}' (attendu : NomAction:fichier.txt)")
        continue  # Passe à l'élément suivant

    # Sépare le texte en deux parties autour du premier ":" :
    # nom_action = "Airbus", chemin_txt = "cotation_Airbus.txt"
    nom_action, chemin_txt = spec.split(":", 1)

    # Récupère les dates et valeurs en float de ce fichier
    dates, valeurs = lire_cotation(chemin_txt)

    if not valeurs:
        print(f"Aucune donnée dans {chemin_txt} pour {nom_action}")
        continue

    # Selon le mode choisi, on prépare les valeurs à tracer sur l'axe vertical (y)
    if mode == "base100":
        premier = valeurs[0]  # Valeur de référence du tout premier point
        if premier == 0:
            print(
                f"Impossible de calculer la base 100 pour {nom_action} (première valeur = 0)"
            )
            continue
        # Ramène chaque valeur à un indice où le 1er jour vaut 100
        y = [(v / premier) * 100 for v in valeurs]
        etiquette = f"{nom_action} (base 100)"
    else:
        # En mode "brut" ou "log", on garde les valeurs en euros telles quelles
        y = valeurs
        etiquette = nom_action

    # Trace la courbe de cette action sur le graphique commun
    plt.plot(dates, y, marker="o", linestyle="-", label=etiquette)
    courbes_tracees += 1

# Si aucune courbe n'a pu être ajoutée, on arrête avant d'enregistrer/afficher
if courbes_tracees == 0:
    print("Aucune courbe n'a pu être tracée.")
    sys.exit(1)

# Ajuste l'axe vertical (y) et le titre selon le mode choisi
if mode == "base100":
    plt.ylabel("Indice (Base 100 = 1er relevé)")
    plt.title("Comparaison multi-actions (Base 100)")
elif mode == "log":
    plt.yscale("log")  # Active l'échelle logarithmique sur l'axe Y
    plt.ylabel("Dernier cours (€, échelle log)")
    plt.title("Comparaison multi-actions (Échelle logarithmique)")
else:
    plt.ylabel("Dernier cours (€)")
    plt.title("Comparaison multi-actions (Valeurs brutes)")

plt.xlabel("Date")  # Légende de l'axe horizontal (x)
plt.xticks(rotation=30)  # Penche les dates à 30° pour qu'elles ne se chevauchent pas
plt.legend()  # Affiche la légende avec le nom de chaque courbe
plt.grid(True)  # Ajoute une grille de lecture derrière les courbes
plt.tight_layout()  # Évite que les titres ou étiquettes soient coupés

# Nom de fichier image automatique selon le mode (ex. : comparaison_base100.png)
sortie_png = f"comparaison_{mode}.png"
plt.savefig(sortie_png, dpi=150, bbox_inches="tight")  # Enregistre l'image sur le disque
print(f"Graphique enregistré dans {sortie_png}")
plt.show()  # Ouvre la fenêtre graphique à l'écran