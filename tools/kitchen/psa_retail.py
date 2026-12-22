#!/usr/bin/env python3
"""Regional retail prices for Kidney Kitchen from PSA OpenSTAT (2018-based, new geographic code), tables 0042M4ARN01-11.
Raw CSVs (year 2026, all months, all places; not kept in the repo, set PSA_CSV_DIR) were, fetched Dec 20 2026 with:
  curl -X POST https://openstat.psa.gov.ph/PXWeb/api/v1/en/DB/2M/2018NEW/0042M4ARN<nn>.px -d '{"query":[{"code":"Year","selection":{"filter":"item","values":["8"]}}],"response":{"format":"csv"}}'
Writes tools/kitchen/psa_retail_2026-11.json: region -> price key -> PHP (per kg, or per piece for _pc keys). Only published values; blanks stay missing."""
import csv, glob, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); MONTH = '2026 November'
REG = {'NCR': '..NCR - National Capital Region', 'CAR': '..CAR - Cordillera Administrative Region', 'I': '..I - Ilocos Region',
       'II': '..II - Cagayan Valley', 'III': '..III - Central Luzon', 'IVA': '..IV-A - CALABARZON', 'MIMAROPA': '..MIMAROPA Region',
       'V': '..V - Bicol Region', 'VI': '..VI - Western Visayas', 'NIR': '..Negros Island Region (NIR)', 'VII': '..VII - Central Visayas',
       'VIII': '..VIII - Eastern Visayas', 'IX': '..IX - Zamboanga Peninsula', 'X': '..X - Northern Mindanao', 'XI': '..XI - Davao Region',
       'XII': '..XII - SOCCSKSARGEN', 'XIII': '..XIII - Caraga', 'BARMM': '..BARMM - Bangsamoro Autonomous Region in Muslim Mindanao'}
NAMES = {'NCR': 'Metro Manila (NCR)', 'CAR': 'Cordillera (CAR)', 'I': 'Ilocos Region', 'II': 'Cagayan Valley', 'III': 'Central Luzon',
         'IVA': 'CALABARZON', 'MIMAROPA': 'MIMAROPA', 'V': 'Bicol Region', 'VI': 'Western Visayas', 'NIR': 'Negros Island Region',
         'VII': 'Central Visayas', 'VIII': 'Eastern Visayas', 'IX': 'Zamboanga Peninsula', 'X': 'Northern Mindanao', 'XI': 'Davao Region',
         'XII': 'SOCCSKSARGEN', 'XIII': 'Caraga', 'BARMM': 'Bangsamoro (BARMM)'}
# Kitchen price key -> PSA commodity names, first published one wins.
MAP = {
 'rice_local_wellmilled': ['RICE, WELL-MILLED, 1 KG'], 'rice_rfa_wellmilled': ['RICE, WELL-MILLED, 1 KG'],
 'rice_local_regular': ['RICE, REGULAR-MILLED, 1 KG'], 'rice_rfa_regular': ['RICE, REGULAR-MILLED, 1 KG'],
 'monggo': ['MONGGO, GREEN, 1 KG'], 'carrot': ['CARROT, 1 KG'], 'labanos': ['RADDISH (LABANOS), 1 KG'],
 'singkamas': ['TURNIP (SINGKAMAS), 1 KG'], 'potato': ['POTATO, 1 KG', 'POTATO, IRISH (WHITE), 1 KG', 'POTATO, BAGUIO, GOOD QUALITY, 1 KG'],
 'kamote': ['SWEET POTATO (CAMOTE), 1 KG'], 'peanut_raw': ['RAW PEANUT, SHELLED, 1 KG'], 'sitaw': ['STRING BEANS, 1 KG'],
 'baguio_beans': ['BAGUIO BEANS, 1 KG'], 'garlic_imported': ['GARLIC, IMPORTED, 1 KG'], 'garlic_local': ['GARLIC, LOCAL, 1 KG', 'GARLIC, NATIVE, 1 KG'],
 'onion_red_local': ['ONION RED CREOLE (BERMUDA RED), 1 KG'], 'onion_white_imported': ['ONION WHITE (YELLOW GRANEX), 1 KG'],
 'ginger': ['GINGER, LOOSE, 1 KG'], 'cucumber': ['CUCUMBER (PIPINO), 1 KG'], 'talong': ['EGGPLANT, LONG, PURPLE, 1 KG'],
 'tomato': ['TOMATO, 1 KG'], 'ampalaya': ['BITTER GOURD (AMPALAYA), FRUIT, 1 KG'], 'sayote': ['CHAYOTE, 1 KG'],
 'upo': ['COMMON GOURD (UPO), 1 KG'], 'patola': ['PATOLA, 1 KG'], 'kalabasa': ['SQUASH, 1 KG'], 'okra': ['OKRA, 1 KG'],
 'cabbage_scorpio': ['CABBAGE, 1 KG'], 'cabbage_rareball': ['CABBAGE, 1 KG'], 'cauliflower': ['CAULIFLOWER, 1 KG'],
 'kangkong': ['KANGKONG, 1 KG'], 'malunggay': ['MALUNGGAY, 1 KG'], 'pechay_baguio': ['PECHAY, CHINESE, 1 KG'],
 'pechay_native': ['PECHAY, NATIVE, 1 KG'], 'onion_leaves': ['ONION LEAVES, 1 KG'],
 'lakatan': ['FRESH FRUIT, BANANA, LAKATAN, MEDIUM, 1 KG'], 'latundan': ['FRESH FRUIT, BANANA, LATUNDAN, MEDIUM, 1 KG'],
 'saba': ['FRESH FRUIT, BANANA, SABA, MEDIUM, 1 KG', 'FRESH FRUIT, BANANA, CARDAVA, MEDIUM, 1 KG'],
 'mango': ['FRESH FRUIT, MANGO, KALABAW, RIPE, MEDIUM, 1 KG', 'FRESH FRUIT, MANGO, RIPE, MEDIUM, 1 KG'],
 'papaya': ['FRESH FRUIT, PAPAYA, SOLO, MEDIUM, 1 KG', 'FRESH FRUIT, PAPAYA, MEDIUM, 1 KG'],
 'pineapple': ['FRESH FRUIT, PINEAPPLE, PINYA, MEDIUM, 1 KG', 'FRESH FRUIT, PINEAPPLE, PINYA, FORMOSA, MEDIUM, 1 KG'],
 'apple_red': ['FRESH FRUIT, APPLE, RED DELICIOUS, MEDIUM, 1 KG'], 'guava': ['FRESH FRUIT, GUAVA, BAYABAS, 1 KG'],
 'calamansi': ['CALAMANSI, LOOSE, 1 KG'], 'watermelon': ['FRESH FRUIT, WATERMELON, PAKWAN, MEDIUM, 1 KG'],
 'melon': ['FRESH FRUIT, CANTALOUPE, MELON, MEDIUM, 1 KG'], 'pomelo': ['FRESH FRUIT, POMELO, MEDIUM, 1 KG'], 'avocado': ['FRESH FRUIT, AVOCADO, 1 KG'],
 'chicken_whole': ['FRESH CHICKEN, FULLY DRESSED, BROILER, 1 KG'], 'chicken_breast': ['FRESH CHICKEN, BREAST, 1 KG'],
 'chicken_liver': ['EDIBLE OFFAL, LIVER, CHICKEN, FRESH, 1 KG'], 'chicken_gizzard': ['EDIBLE OFFAL, GIZZARD, CHICKEN, 1 KG'],
 'egg_white_medium_pc': ['FRESH EGG, CHICKEN, MEDIUM, 1 PC'],
 'tilapia_medium': ['FRESH FISH, TILAPIA, MEDIUM, 1 KG'], 'bangus_medium': ['FRESH FISH, MILKFISH, BANGUS, MEDIUM, 1 KG'],
 'galunggong_local_medium': ['FRESH FISH, ROUND SCAD, GALUNGGONG, MEDIUM, 1 KG'], 'tamban': ['FRESH FISH, SARDINE, TAMBAN, MEDIUM, 1 KG'],
 'tambakol': ['FRESH FISH, TUNA, YELLOW-FIN (TAMBAKOL), MEDIUM, 1 KG'],
 'shrimp': ['FRESH SHRIMP, SUAJE, MEDIUM, 1 KG', 'FRESH SHRIMP, SUAJE, 1 KG', 'FRESH SHRIMP, PUTI, MEDIUM, 1 KG', 'FRESH SHRIMP, WHITE, MEDIUM, 1 KG', 'FRESH SHRIMP, PASAYAN, MEDIUM, 1 KG'],
 'crab': ['FRESH CRABS, ALIMASAG, MEDIUM, 1 KG'],
 'quail_egg_pc': ['FRESH EGG, QUAIL, LOOSE, 1 PC'], 'mayamaya': ['FRESH FISH, SNAPPER, MAYA-MAYA, MEDIUM, 1 KG'],
 'tulingan': ['FRESH FISH, TULINGAN (FRIGATE TUNA), MEDIUM, 1 KG', 'FRESH FISH, ALOY/TULINGAN, MEDIUM, 1 KG'], 'hito': ['FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG'],
 'clams': ['FRESH SHELLS, CLAMS, 1 KG'], 'tahong': ['FRESH SHELLS, TAHONG, 1 KG'],
 'squid': ['FRESH SQUID, MEDIUM, 1 KG'],
}
rows = {}
for f in sorted(glob.glob(os.path.join(os.environ.get('PSA_CSV_DIR', '/mnt/project-files/kidney-kitchen-preview/psa-2026'), 'c*.csv'))):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        v = r.get(MONTH, '').strip()
        try: rows[(r['Geolocation'], r['Commodity'])] = float(v)
        except ValueError: pass
out = {}
for code, geo in REG.items():
    p = {}
    for key, names in MAP.items():
        for n in names:
            if (geo, n) in rows: p[key] = rows[(geo, n)]; break
    out[code] = {'name': NAMES[code], 'prices': p}
nat = {}
for key, names in MAP.items():
    for n in names:
        v = rows.get(('Philippines', n), rows.get(('PHILIPPINES', n)))
        if v is not None: nat[key] = v; break
doc = {'source': 'Philippine Statistics Authority, OpenSTAT: Retail Prices of Agricultural Commodities by Geolocation, Commodity, Year and Period (2018-based, new geographic code)',
       'url': 'https://openstat.psa.gov.ph/PXWeb/pxweb/en/DB/DB__2M__2018NEW/', 'month': 'November 2026', 'regions': out, 'national': nat}
json.dump(doc, open(os.path.join(HERE, 'psa_retail_2026-11.json'), 'w'), indent=1, ensure_ascii=False)
for c, v in out.items(): print(c.ljust(9), len(v['prices']))
print('national', len(nat))
