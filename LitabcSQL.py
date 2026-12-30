from datetime import datetime

file = open('abc.txt', 'r', encoding="utf-8")

# 1. Affichage de la création de la base et de la table
print("CREATE DATABASE IF NOT EXISTS bourse;")
print("USE bourse;")
print("""CREATE TABLE IF NOT EXISTS cotations (
        nom VARCHAR(50),
        d1 DATETIME,
        dernier DECIMAL(10,2),
        variation DECIMAL(6,2),
        volume BIGINT,
        capi BIGINT
        );""")

line = file.readline()
debut = False
cotation_en_cours = []

while line:
    # Repérer le début des cotations à AccorHotels
    if line.startswith("AccorHotels"):
        debut = True
        
    if debut:
        lineOK = ""
        for carac in line:
            if carac == ',':
                carac = '.'
            if carac == '%':
                carac = ''
            if carac == ';':
                carac = ''
            if carac == '\n':
                carac = ''
            if carac == '#':
                carac = ''
            lineOK = lineOK + carac
            
        # Nettoyage des caractères invisibles
        lineOK = lineOK.replace("&#xA0;","").replace("&xA0","").replace("\xa0","").strip()
        
        if lineOK:
            cotation_en_cours.append(lineOK)
            
            # Dès qu'on a les 5 lignes d'une action
            if len(cotation_en_cours) == 5:
                nom, dernier, variation, volume, capi = cotation_en_cours
                
                # Nettoyage des espaces dans les grands nombres
                volume_propre = volume.replace(" ", "")
                capi_propre = capi.replace(" ", "")
                
                # Récupération de la date et heure actuelles au format SQL
                date_actuelle = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Affichage de l'INSERT au format exact de la prof
                print(f"INSERT INTO cotations VALUES ('{nom}', '{date_actuelle}', {dernier}, {variation}, {volume_propre}, {capi_propre});")
                
                # On réinitialise pour l'action suivante
                cotation_en_cours = []
        
        # Arrêter le traitement proprement après Vinci
        if line.strip() == "Vinci":
            # On lit les 4 lignes restantes de Vinci
            for i in range(4):
                line = file.readline()
                lineOK = ""
                for carac in line:
                    if carac == ',': carac = '.'
                    if carac == '%': carac = ''
                    if carac == ';': carac = ''
                    if carac == '\n': carac = ''
                    if carac == '#': carac = ''
                    lineOK = lineOK + carac
                lineOK = lineOK.replace("&#xA0;","").replace("&xA0","").replace("\xa0","").strip()
                if lineOK:
                    cotation_en_cours.append(lineOK)
            
            if len(cotation_en_cours) == 5:
                nom, dernier, variation, volume, capi = cotation_en_cours
                volume_propre = volume.replace(" ", "")
                capi_propre = capi.replace(" ", "")
                date_actuelle = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"INSERT INTO cotations VALUES ('{nom}', '{date_actuelle}', {dernier}, {variation}, {volume_propre}, {capi_propre});")
            break
            
    line = file.readline()

file.close()
