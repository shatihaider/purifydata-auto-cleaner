
# =========================================================================
# SYSTEME : PurifyData - Le Nettoyeur Automatique Universel de Données
# RÔLE : Développeur Web & Data Engineer Freelance
# AUTEUR : Shati Haider
# DESCRIPTION : Framework automatisé pour le traitement des anomalies génériques
# =========================================================================

import pandas as pd
import numpy as np

class PurifyData:
    def __init__(self, file_path):
        """Initialisation de l'outil avec le chemin du fichier CSV."""
        self.file_path = file_path
        self.df = pd.read_csv(file_path)
        self.initial_rows = len(self.df)
        
    def inspecter(self):
        """Inspection initiale automatique de la base de données."""
        print("--- 📊 INSPECTION AUTOMATIQUE DE PURIFYDATA ---")
        print(f"Nombre total de lignes détectées : {self.initial_rows}")
        print(f"Nombre total de colonnes : {len(self.df.columns)}")
        print("Doublons totaux détectés :", self.df.duplicated().sum())
        print("Valeurs manquantes par colonne :\n", self.df.isnull().sum())
        print("-" * 50 + "\n")

    def nettoyer_texte(self):
        """Nettoyage automatique de toutes les colonnes textuelles (Casse et espaces)."""
        colonnes_texte = self.df.select_dtypes(include=['object']).columns
        for col in colonnes_texte:
            self.df[col] = self.df[col].astype(str).str.strip()
            if 'mail' not in col.lower():
                self.df[col] = self.df[col].str.capitalize()
        print("🧼 [INFO] Les colonnes textuelles ont été harmonisées et normalisées.")

    def traiter_valeurs_manquantes(self):
        """Imputation automatique des valeurs manquantes (NaN) selon le type de colonne."""
        colonnes_num = self.df.select_dtypes(include=[np.number]).columns
        for col in colonnes_num:
            if self.df[col].isnull().sum() > 0:
                self.df[col] = self.df[col].fillna(self.df[col].median())
                
        colonnes_texte = self.df.select_dtypes(include=['object']).columns
        for col in colonnes_texte:
            if self.df[col].isnull().sum() > 0:
                self.df[col] = self.df[col].fillna('Inconnu')
        print("🧼 [INFO] Toutes les valeurs manquantes (NaN) ont été traitées automatiquement.")

    def executer_pipeline_total(self, output_path='purified_data.csv'):
        """Exécution complète du traitement et sauvegarde du fichier propre."""
        print("--- 🚀 LANCEMENT DU PIPELINE DE PURIFICATION AUTOMATIQUE ---")
        self.df = self.df.drop_duplicates()
        self.nettoyer_texte()
        self.traiter_valeurs_manquantes()
        self.df.to_csv(output_path, index=False)
        
        final_rows = len(self.df)
        print(f"\n🎯 [SUCCESS] Nettoyage terminé avec succès par PurifyData !")
        print(f"Lignes initiales : {self.initial_rows} -> Lignes purifiées : {final_rows}")
        print(f"Fichier nettoyé sauvegardé sous : '{output_path}'\n")
        return self.df