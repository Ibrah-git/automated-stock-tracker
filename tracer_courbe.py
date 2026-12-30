import sys
import matplotlib.pyplot as plt

# 1er argument : nom de l'action (ex. : "Airbus")
# 2e argument : fichier .txt (ex. : "cotation_Airbus.txt")
action = sys.argv[1] if len(sys.argv) > 1 else "Action" ## Nom de l'action par défaut si aucun argument n'est fourni
NOM_PROPRE = action.replace(" ", "_") ## Remplace les espaces par des underscores pour créer un nom de fichier propre
fichier_txt = sys.argv[2] if len(sys.argv) > 2 else f"cotation_{NOM_PROPRE}.txt"  ## Nom du fichier .txt par défaut si aucun argument n'est fourni

dates = [] ## Liste pour stocker les dates
valeurs = []

with open(fichier_txt, "r", encoding="utf-8") as f:  ## On ouvre le fichier en lecture avec l'encodage UTF-8 pour gérer les caractères spéciaux
    for ligne in f:
        ligne = ligne.strip() ## On supprime les espaces et les sauts de ligne au début et à la fin de la ligne
        if not ligne: ## Si la ligne est vide, on passe à la suivante
            continue
        colonnes = ligne.split("\t") ## On sépare la ligne en colonnes en utilisant le tabulateur comme séparateur
        if len(colonnes) >= 2:  ## On vérifie qu'il y a au moins deux colonnes (date et valeur)
            dates.append(colonnes[0]) ## On ajoute la date à la liste des dates
            valeurs.append(float(colonnes[1].replace(",", ".")))  ## On convertit la valeur en float pour pouvoir la tracer correctement et on l'ajoute à la liste des valeurs

plt.figure(figsize=(8, 4.5))
plt.plot(dates, valeurs, marker="o", linestyle="-", label=action)

plt.title(f"Évolution de la cotation - {action}")
plt.xlabel("Date")
plt.ylabel("Dernier cours (€)")
plt.xticks(rotation=30)
plt.legend()
plt.grid(True)
plt.tight_layout()

sortie_png = f"courbe_{NOM_PROPRE.lower()}.png" ## Nom du fichier de sortie pour le graphique
plt.savefig(sortie_png, dpi=150, bbox_inches="tight") ## Sauvegarde le graphique dans un fichier PNG avec une résolution de 150 dpi et ajuste les marges pour que tout soit visible
print(f"Graphique enregistré dans {sortie_png}")
plt.show() ## Affiche le graphique à l'écran pour visualiser le résultat