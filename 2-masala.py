import os
os.system("cls")

import datetime
yil = int(input("Yil: "))
oy = int(input("Oy: "))
kun = int(input("Kun: "))

tugilgan_sana = datetime.date(yil, oy, kun)

bugun = datetime.date.today()
kunlar_farqi = (bugun - tugilgan_sana).days

print(f"{kunlar_farqi} kun o'tdi")
