# #!/bin/bash 

# # Arrêter le script immédiatement si une commande échoue
# #set -e

# echo "=== 1. Récupération de la page HTML avec wget ==="
# # Remplace URL_DU_SITE par l'adresse exacte de la page des cotations
# URL_DU_SITE="https://www.abcbourse.com/marches/indice_cac40"
# wget -O abc.html "$URL_DU_SITE"

# echo "=== 2. Transformation HTML -> fichier texte nettoyé ==="
# # Si tu as un script dédié (ex: enleveBALISE.py), utilise-le ici :
# python3 enleveBALISE.py > abc.txt
# # Sinon, voici un nettoyage de base des balises HTML en attendant :
# #sed 's/<[^>]*>//g' abc.html > abc2.txt

# echo "=== 3. Génération du script SQL via Python ==="
# python3 LitabcSQL.py > insertion.sql

# echo "=== 4. Démarrage de MySQL et exécution du script SQL ==="
# #sudo service mysql start
# #mysql -u root -p < insertion.sql
# #sudo mysql < insertion.sql
# #sudo mysql
# mysql -u bourse_user -p'open!bourse2026' bourse < insertion.sql
# echo "--- Explorons vos Données Boursière👁️💰 ---" 
# #sudo mysql -e "SHOW DATABASES; USE bourse; SHOW TABLES;" 
# mysql -u bourse_user -p'open!bourse2026' -e "SHOW DATABASES; USE bourse; SHOW TABLES;"
# echo "--- TOP 5 DES PLUS HAUTES HAUSSES 📈 ---"
# #sudo mysql -e "USE bourse; SELECT nom, dernier, variation, volume"
# mysql -u bourse_user -p'open!bourse2026' -e "USE bourse; SELECT nom, dernier, variation, volume FROM cotations ORDER BY variation DESC LIMIT 5;"
# FROM cotations
# ORDER BY variation DESC
# LIMIT 5;" 

# echo "--- TOP 5 DES FORTES BAISSES 📉 ---" 
# mysql -u bourse_user -p'open!bourse2026' -e "USE bourse; SELECT nom, dernier, variation, volume
# FROM cotations
# ORDER BY variation ASC
# LIMIT 5;"

# echo "--- LES ACTIONS LES PLUS ECHANGES 📊 ---" 
# mysql -u bourse_user -p'open!bourse2026' -e "USE bourse; SELECT nom,d1, dernier, volume, capi
# FROM cotations
# ORDER BY volume DESC
# LIMIT 5;"
# echo "--- LES PLUS GROSSES CAPITALISATION 📈 ---" 
# mysql -u bourse_user -p'open!bourse2026' -e "USE bourse; SELECT nom, dernier, capi, variation
# FROM cotations
# ORDER BY capi DESC
# LIMIT 5;" 

# echo "=== Terminé ! Base et données mises à jour avec succès.✅ ==="
# #EOF



#!/bin/bash 

# Arrêter le script immédiatement si une commande échoue
#set -e

cd /home/ibrah/projet_tutore1

echo "=== 1. Récupération de la page HTML avec wget ==="
# Remplace URL_DU_SITE par l'adresse exacte de la page des cotations
URL_DU_SITE="https://www.abcbourse.com/marches/indice_cac40"
wget -O abc.html "$URL_DU_SITE"

echo "=== 2. Transformation HTML -> fichier texte nettoyé ==="
# Si tu as un script dédié (ex: enleveBALISE.py), utilise-le ici :
python3 enleveBALISE.py > abc.txt
# Sinon, voici un nettoyage de base des balises HTML en attendant :
#sed 's/<[^>]*>//g' abc.html > abc2.txt

echo "=== 3. Génération du script SQL via Python ==="
python3 LitabcSQL.py > insertion.sql

echo "=== 4. Démarrage de MySQL et exécution du script SQL ==="
#sudo service mysql start
#mysql -u root -p < insertion.sql
#sudo mysql < insertion.sql
#sudo mysql
service mysql status >/dev/null 2>&1 || service mysql start >/dev/null 2>&1 || true
mysql bourse < insertion.sql

echo "--- Explorons vos Données Boursière👁️💰 ---"
#sudo mysql -e "SHOW DATABASES; USE bourse; SHOW TABLES;"
mysql -e "SHOW DATABASES; USE bourse; SHOW TABLES;"

echo "--- TOP 5 DES PLUS HAUTES HAUSSES 📈 ---"
#sudo mysql -e "USE bourse; SELECT nom, dernier, variation, volume"
#FROM cotations
#ORDER BY variation DESC
#LIMIT 5;"
mysql -e "USE bourse; SELECT nom, dernier, variation, volume FROM cotations ORDER BY variation DESC LIMIT 5;"

echo "--- TOP 5 DES FORTES BAISSES 📉 ---"
mysql -e "USE bourse; SELECT nom, dernier, variation, volume
FROM cotations
ORDER BY variation ASC
LIMIT 5;"

echo "--- LES ACTIONS LES PLUS ECHANGES 📊 ---"
mysql -e "USE bourse; SELECT nom,d1, dernier, volume, capi
FROM cotations
ORDER BY volume DESC
LIMIT 5;"

echo "--- LES PLUS GROSSES CAPITALISATION 📈 ---"
mysql -e "USE bourse; SELECT nom, dernier, capi, variation
FROM cotations
ORDER BY capi DESC
LIMIT 5;"

echo "=== Terminé ! Base et données mises à jour avec succès.✅ ==="
#EOF