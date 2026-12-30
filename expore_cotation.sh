#!/bin/bash

# Vérifie qu'on a bien au moins 3 arguments : nom de l'action, date de début, date de fin
if [ "$#" -lt 3 ]; then
  echo "Usage: $0 \"NomAction\" \"YYYY-MM-DD\" \"YYYY-MM-DD\" [fichier.txt]"
  exit 1
fi

ACTION="$1"
DATE_DEBUT="$2"
DATE_FIN="$3"

# Remplace les espaces par des underscores pour un nom de fichier propre (ex. : "Air Liquide" -> "Air_Liquide")
NOM_PROPRE="${ACTION// /_}"

# Utilise le 4e argument s'il est fourni, sinon crée cotation_<Action>.txt
FICHIER_TXT="${4:-cotation_${NOM_PROPRE}.txt}"

# Exporte une seule valeur par jour (la dernière heure MAX(d1) de la journée) dans le .txt
mysql -N -B -e "
USE bourse;
SELECT DATE(c.d1) AS jour, c.dernier
FROM cotations c
INNER JOIN (
    SELECT DATE(d1) AS jour, MAX(d1) AS derniere_heure
    FROM cotations
    WHERE nom = '$ACTION'
      AND DATE(d1) BETWEEN '$DATE_DEBUT' AND '$DATE_FIN'
    GROUP BY DATE(d1)
) t
  ON DATE(c.d1) = t.jour AND c.d1 = t.derniere_heure
WHERE c.nom = '$ACTION'
ORDER BY jour ASC;
" > "$FICHIER_TXT"

echo "Export terminé dans $FICHIER_TXT :"
cat "$FICHIER_TXT"