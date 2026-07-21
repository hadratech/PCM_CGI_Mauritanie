# PCM_CGI_Mauritanie_Harmonise-v3
import csv
import json
import re

# Charger le fichier JSON source
with open('PCM_CGI_Mauritanie_Bilingue.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

plan_headers = [
  "Code",
  "Nom du compte",
  "Type",
  "Lettrage des paiements",
  "Sociétés",
  "État",
  "Nature",
  "Impôts applicables",
  "Risque CGI",
  "Hiérarchie",
]


def normalize_code(code, index):
    if not code:
        return f"{index:04d}"
    value = str(code).strip()
    digits = ''.join(ch for ch in value if ch.isdigit())
    return digits or f"{index:04d}"


def infer_account_type(code, item):
    explicit = item.get('type') or item.get('account_type')
    if explicit:
        return explicit

    if code.startswith('10'):
        return 'Capitaux propres'
    if code.startswith(('15', '16', '19')):
        return 'Dettes à court terme'
    if code.startswith(('20', '21', '22', '25', '27', '28')):
        return 'Actifs non courants'
    if code.startswith(('30', '31', '35', '58')):
        return 'Actifs circulants'
    if code.startswith('40'):
        return 'Fournisseur'
    if code.startswith('41'):
        return 'Client'
    if code.startswith(('42', '43', '44', '45')):
        return 'Dettes à court terme'
    if code.startswith(('50', '51', '52', '53', '54', '55', '56', '57')):
        return 'Banque et espèces'
    if code.startswith(('60', '61', '62', '63', '64', '65', '66', '67', '68', '69')):
        return 'Charges'
    if code.startswith(('70', '71', '72', '74', '75', '76', '77', '78', '79')):
        return 'Revenus'

    if item.get('etat', '').upper() == 'BILAN':
        nat = item.get('nature') or item.get('nat') or ''
        if nat.upper() == 'ACTIF':
            return 'Actif'
        if nat.upper() == 'PASSIF':
            return 'Passif'

    return 'Hors bilan'


def infer_lettrage(code, label, item):
    explicit = item.get('lettrage')
    if explicit is not None:
        return str(explicit)

    normalized_label = (label or '').upper()
    if code.startswith('40'):
        if 'AVANCE' in normalized_label or 'ACOMPTE' in normalized_label:
            return 'False'
        return 'True'

    if code.startswith('41'):
        return 'True'

    if code.startswith(('42', '43', '44', '45')):
        if 'TVA' in normalized_label and ('DÉDUCTIBLE' in normalized_label or 'DEDUCTIBLE' in normalized_label or 'COLLECTÉE' in normalized_label or 'COLLECTEE' in normalized_label):
            return 'False'
        return 'True'

    if code.startswith('58'):
        return 'True'

    if any(keyword in normalized_label for keyword in ('FOURNISSEUR', 'CLIENT', 'PERSONNEL', 'ASSOCIÉS', 'ASSOCIES', 'DIVIDENDES', 'SECURITÉ SOCIALE', 'SECURITE SOCIALE', 'IMPÔTS', 'IMPOTS', 'VIREMENT')):
        return 'True'

    return 'False'

with open('plan_comptable_mauritanie.csv', 'w', encoding='utf-8', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=plan_headers)
    writer.writeheader()

    for index, item in enumerate(data, start=1):
        label = item.get('label', '').strip()
        if not label:
            continue

        raw_code = item.get('code') or item.get('account_code') or item.get('number')
        code = normalize_code(raw_code, index)
        account_type = infer_account_type(code, item)
        lettrage = infer_lettrage(code, label, item)
        company = item.get('company') or item.get('societe') or 'DELTA TES'
        state = item.get('state') or item.get('etat') or 'Actif'
        nature = item.get('nature') or ''
        taxes = item.get('taxes') or item.get('impots_applicables') or ''
        risk = item.get('risque_cgi') or item.get('risque') or ''

        hierarchy = item.get('hierarchy') or item.get('account_hierarchy')
        if not hierarchy:
            parent_code = item.get('parent') or item.get('parent_code') or item.get('account_parent')
            if parent_code:
                hierarchy = parent_code
            else:
                code_str = str(code)
                segments = [seg for seg in re.split(r'[.\-/]', code_str) if seg]
                hierarchy = ' > '.join(segments[:-1]) if len(segments) > 1 else ''

        writer.writerow({
            'Code': code,
            'Nom du compte': label,
            'Type': account_type,
            'Lettrage des paiements': lettrage,
            'Sociétés': company,
            'État': state,
            'Nature': nature,
            'Impôts applicables': taxes,
            'Risque CGI': risk,
            'Hiérarchie': hierarchy,
        })

print("✅ Plan comptable généré : plan_comptable_mauritanie.csv")