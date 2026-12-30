import sys

# Prend le chemin du .txt en argument si donné, sinon lit cotation.txt par défaut
fichier_txt = sys.argv[1] if len(sys.argv) > 1 else "cotation.txt"

dates = []
valeurs = []

with open(fichier_txt, "r", encoding="utf-8") as f:  ## On ouvre le fichier en lecture avec l'encodage UTF-8 pour gérer les caractères spéciaux
    for ligne in f:
        ligne = ligne.strip() ## On supprime les espaces et les sauts de ligne au début et à la fin de la ligne
        if not ligne:
            continue
        colonnes = ligne.split("\t") ## On sépare la ligne en colonnes en utilisant le tabulateur comme séparateur
        if len(colonnes) >= 2: ## On vérifie qu'il y a au moins deux colonnes (date et valeur)
            date_jour = colonnes[0] ### On récupère la date du jour (première colonne)
            valeur_float = float(colonnes[1].replace(",", ".")) ## On convertit la valeur en float pour pouvoir la tracer correctement
            dates.append(date_jour)  ## On ajoute la date à la liste des dates
            valeurs.append(valeur_float) ## On ajoute la valeur à la liste des valeurs

print("Fichier lu :", fichier_txt)  ## On affiche le nom du fichier lu pour confirmation
print("Dates :", dates) ## On affiche la liste des dates pour vérification 
print("Valeurs (float) :", valeurs) ## On affiche la liste des valeurs converties en float pour vérification
if valeurs:
    print("Type du premier élément :", type(valeurs[0])) ## On affiche le type du premier élément de la liste des valeurs pour confirmer qu'il s'agit bien d'un float