# =========================================================================
# SCRIPT : Test d'intégration de l'outil PurifyData
# AUTEUR : Shati Haider
# =========================================================================

from purifydata import PurifyData

# 1. Charger l'outil en lui donnant le fichier pollué de VeloVert
nettoyeur = PurifyData('velovert_raw_sales.csv')

# 2. Lancer l'inspection automatique initiale
nettoyeur.inspecter()

# 3. Exécuter tout le processus de nettoyage automatique en un clic
df_propre = nettoyeur.executer_pipeline_total(output_path='velovert_via_purifydata.csv')