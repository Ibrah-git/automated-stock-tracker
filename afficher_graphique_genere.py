# Fichier généré automatiquement par generer_script.py
# Tu peux exécuter ce fichier directement avec : python3 afficher_graphique_genere.py

import matplotlib.pyplot as plt

# --- Paramètres injectés automatiquement ---
MODE = 'base100'
SERIES = [('Bouygues', 'cotation_Bouygues.txt'), ('Capgemini', 'cotation_Capgemini.txt'), ('Engie', 'cotation_Engie.txt'), ('BnpParibas', 'cotation_BnpParibas.txt'), ('CreditAgricole', 'cotation_CreditAgricole.txt'), ('Michelin', 'cotation_Michelin.txt'), ('Safran', 'cotation_Safran.txt'), ('BureauVeritas', 'cotation_BureauVeritas.txt')]
TITRE = 'Comparaison (2026-12-17 au 2026-12-24) - mode base100'
FICHIER_PNG = 'graphique_base100.png'

# --- Partie fixe : lecture d'un fichier .txt (date + cours en float) ---
def lire_cotation(chemin_txt):
    dates = []
    valeurs = []
    with open(chemin_txt, 'r', encoding='utf-8') as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:
                continue
            colonnes = ligne.split('\t')
            if len(colonnes) >= 2:
                dates.append(colonnes[0])
                valeurs.append(float(colonnes[1].replace(',', '.')))
    return dates, valeurs

# --- Partie fixe : tracé de toutes les courbes ---
plt.figure(figsize=(9, 5))

for nom_action, chemin_txt in SERIES:
    dates, valeurs = lire_cotation(chemin_txt)
    if not valeurs:
        print(f'Aucune valeur trouvée dans {chemin_txt} pour {nom_action}')
        continue

    if MODE == 'base100' and valeurs[0] != 0:
        # Ramène chaque cours à un indice où le 1er jour vaut 100
        y = [(v / valeurs[0]) * 100 for v in valeurs]
        leg = f'{nom_action} (base 100)'
    else:
        y = valeurs
        leg = nom_action

    plt.plot(dates, y, marker='o', linestyle='-', label=leg)

# --- Partie fixe : réglage des axes et de l'échelle ---
if MODE == 'base100':
    plt.ylabel('Indice (Base 100 = 1er relevé)')
elif MODE == 'log':
    plt.yscale('log')
    plt.ylabel('Dernier cours (€, échelle log)')
else:
    plt.ylabel('Dernier cours (€)')

plt.title(TITRE)
plt.xlabel('Date')
plt.xticks(rotation=30)
plt.legend()
plt.grid(True)
plt.tight_layout()

# --- Partie fixe : sauvegarde et affichage ---
plt.savefig(FICHIER_PNG, dpi=150, bbox_inches='tight')
print('Image enregistrée sous :', FICHIER_PNG)
plt.show()
