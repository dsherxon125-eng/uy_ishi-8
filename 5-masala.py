import os
os.system("cls")

lugat = {
    "salom": "hello",
    "dastur": "program",
    "yordam": "help",
    "kitob": "book"
}

data = ["salom", "dastur", 2.5, "yordam", 34, "kitob"]
natija = {}

for item in data:
    if isinstance(item, str):
        natija[item] = lugat.get(item, "Tarjima topilmadi")

print(natija)
