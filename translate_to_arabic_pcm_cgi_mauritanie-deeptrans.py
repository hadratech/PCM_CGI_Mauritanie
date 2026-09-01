# PCM_CGI_Mauritanie_Harmonise-v3
import csv
import json
from datetime import date
from deep_translator import GoogleTranslator
import time

# Charger le fichier JSON source
with open('PCM_CGI_Mauritanie_Harmonise-v3.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Initialiser le traducteur (français -> arabe)
translator = GoogleTranslator(source='fr', target='ar')

# Parcourir tous les comptes
for item in data:
    label_fr = item.get('label', '')
    if not label_fr:
        continue
    # Vérifier si le label contient déjà un tiret (pour éviter la double traduction)
    if ' - ' in label_fr:
        # Déjà bilingue, on garde tel quel
        continue
    # Traduire en arabe
    try:
        label_ar = translator.translate(label_fr)
        # Construire le nouveau label : français - arabe
        item['label'] = f"{label_fr} - {label_ar}"
        print(f"✅ {label_fr} -> {item['label']}")
        # Pause pour respecter les limites de l'API
        time.sleep(0.5)
    except Exception as e:
        print(f"❌ Erreur pour '{label_fr}' : {e}")
        item['label'] = label_fr  # on garde l'original

# Sauvegarder le nouveau fichier JSON
with open('PCM_CGI_Mauritanie_Bilingue.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("✅ Traduction terminée. Fichier JSON généré : PCM_CGI_Mauritanie_Bilingue.json")
