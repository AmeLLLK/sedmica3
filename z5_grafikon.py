# =============================================================
# ZADATAK 5: Grafikon - rođendani po mjesecima
# Uvod u analizu podataka - Vježbe, Sedmica 3
# =============================================================
# Nacrtaj stupčasti grafikon (bar chart) koji pokazuje koliko
# studenata iz real_birthdays.txt je rođeno u svakom mjesecu.
# (Prvo instaliraj matplotlib, vidi primjer p5_grafikon.py.)
# =============================================================
import os
from collections import Counter
from matplotlib import pyplot as plt

FAJL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "real_birthdays.txt")
MJESECI = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun",
           "Jul", "Avg", "Sep", "Okt", "Nov", "Dec"]

# a) Učitaj datume i prebroj koliko ih je u svakom mjesecu.
#    Mjesec je dio iza crtice: "15-06" -> 6
mjeseci_brojac = Counter()
with open(FAJL, "r", encoding="utf-8") as f:
    for linija in f:
        linija = linija.strip()
        if linija:
            # Format je DD-MM, mjesec je drugi dio nakon split('-')
            mjesec_str = linija.split("-")[1]
            mjeseci_brojac[mjesec_str] += 1

# b) Napravi listu broj_po_mjesecima sa 12 brojeva, redom od januara do decembra.
broj_po_mjesecima = []
for m in range(1, 13):
    # Formatiramo u dvocifreni string npr. "01", "02", ..., "12"
    kljuc = f"{m:02d}"
    broj_po_mjesecima.append(mjeseci_brojac[kljuc])

print("Broj rođendana po mjesecima:", broj_po_mjesecima)

# c) & d) BONUS:
#    - Mjesec sa najviše rođendana obojiti drugom bojom
max_broj = max(broj_po_mjesecima)
boje = []
for broj in broj_po_mjesecima:
    if broj == max_broj:
        boje.append("#F2A541")  # Istaknuta narandžasta boja za najviši stupac
    else:
        boje.append("#3A7CA5")  # Standardna plava boja za ostale

# Kreiranje grafikona
plt.figure(figsize=(10, 6))
stupci = plt.bar(MJESECI, broj_po_mjesecima, color=boje)

# Naslovi i labele
plt.title("Rođendani po mjesecima (38 studenata)", fontsize=14, fontweight="bold")
plt.xlabel("Mjeseci", fontsize=12)
plt.ylabel("Broj rođendana", fontsize=12)

# Ispis broja iznad svakog stupca
for stupac in stupci:
    visina = stupac.get_height()
    plt.text(
        stupac.get_x() + stupac.get_width() / 2,
        visina + 0.1,
        str(visina),
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold"
    )

# Podešavanje granice Y ose da tekst iznad stupaca lijepo stane
plt.ylim(0, max_broj + 1.5)

# Čuvanje slike PRIJE plt.show()
plt.savefig("z5_grafikon.png", dpi=300, bbox_inches="tight")

# Prikaz grafikona
plt.show()