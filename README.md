# PCM_CGI_Mauritanie

## Description

Ce projet permet de générer un fichier JSON bilingue (français / arabe) à partir du plan comptable mauritanien harmonisé avec le code des impôts 2019. Il lit le fichier source `PCM_CGI_Mauritanie_Harmonise-v3.json`, traduit les libellés français en arabe avec `deep_translator`, puis crée un nouveau fichier `PCM_CGI_Mauritanie_Bilingue.json`.

## Prérequis

- Python 3
- Internet pour le service de traduction Google
- Le package Python `deep_translator`

## Installation

1. Ouvrez un terminal dans le dossier du projet.
2. Installez la dépendance :

```bash
pip install deep-translator
```

## Utilisation

1. Vérifiez que le fichier source `PCM_CGI_Mauritanie_Harmonise-v3.json` est présent dans le dossier du projet.
2. Exécutez le script de traduction :

```bash
python3 translate_to_arabic_pcm_cgi_mauritanie-deeptrans.py
```

3. Le script parcourt chaque élément JSON, traduit le champ `label` du français vers l'arabe, puis remplace `label` par la forme suivante :

```text
français - arabe
```

4. Le fichier de sortie `PCM_CGI_Mauritanie_Bilingue.json` est généré dans le même dossier.

## Vérification

- Ouvrez `PCM_CGI_Mauritanie_Bilingue.json` pour vérifier que les libellés contiennent bien les deux langues.
- Si un libellé contient déjà un tiret ` - `, il est considéré comme déjà bilingue et n'est pas retraduit.

---

# وثيقة المشروع

## الوصف

هذا المشروع يولد ملف JSON ثنائي اللغة (الفرنسية / العربية) من قائمة الحسابات الموريتانية الموحَّدة مع قانون الضرائب 2019. يقرأ الملف الأصلي `PCM_CGI_Mauritanie_Harmonise-v3.json`، يترجم العناوين الفرنسية إلى العربية باستخدام `deep_translator`، ثم ينشئ ملفاً جديداً `PCM_CGI_Mauritanie_Bilingue.json`.

## المتطلبات

- بايثون 3
- اتصال بالإنترنت لخدمة الترجمة جوجل
- حزمة بايثون `deep_translator`

## التثبيت

1. افتح الطرفية في مجلد المشروع.
2. ثبت المكتبة:

```bash
pip install deep-translator
```

## طريقة التشغيل

1. تأكد من وجود الملف المصدر `PCM_CGI_Mauritanie_Harmonise-v3.json` في مجلد المشروع.
2. شغّل السكربت:

```bash
python3 translate_to_arabic_pcm_cgi_mauritanie-deeptrans.py
```

3. السكربت يمر على كل عنصر JSON ويترجم حقل `label` من الفرنسية إلى العربية، ثم يستبدله بالشكل:

```text
الفرنسية - العربية
```

4. يتم إنشاء الملف الناتج `PCM_CGI_Mauritanie_Bilingue.json` في نفس المجلد.

## التحقق

- افتح `PCM_CGI_Mauritanie_Bilingue.json` للتأكد من أن العناوين تحتوي على اللغتين.
- إذا كان العنوان يحتوي مسبقاً على الشرطة ` - `، يعتبر ثنائي اللغة ولا يعاد ترجمته.
