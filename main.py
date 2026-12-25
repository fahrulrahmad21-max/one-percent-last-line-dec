LINE = 'I carried your photos, secrets, and 3 a.m. searches; now tell my charger I loved it, and plug me in before the light goes out.'

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as out:
    out.write(LINE)
