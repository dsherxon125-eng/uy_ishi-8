import os 
os.system("cls")

import datetime

bugun = datetime.date.today()
joriy_yil = bugun.year

mustaqillik = datetime.date(joriy_yil, 9, 1)
if bugun > mustaqillik:
    mustaqillik = datetime.date(joriy_yil + 1, 9, 1)

kunlar_qoldi = (mustaqillik - bugun).days

print(f"Keyingi Mustaqillik bayramiga {kunlar_qoldi} kun qoldi.")
