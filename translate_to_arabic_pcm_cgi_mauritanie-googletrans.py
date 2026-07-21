# PCM_CGI_Mauritanie_Harmonise-v3
import json
from googletrans import Translator
import time

with open('PCM_CGI_Mauritanie_Harmonise-v3.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

translator = Translator()

for item in data:
    label_fr = item.get('label', '')
    if not label_fr or ' - ' in label_fr:
        continue
    try:
        result = translator.translate(label_fr, src='fr', dest='ar')
        label_ar = result.text
        item['label'] = f"{label_fr} - {label_ar}"
        print(f"✅ {label_fr} -> {item['label']}")
        time.sleep(0.5)
    except Exception as e:
        print(f"❌ Erreur pour '{label_fr}' : {e}")

with open('PCM_CGI_Mauritanie_Bilingue.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ Traduction terminée.")