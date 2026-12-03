# =============================================================
# ZADATAK 4: PROJEKAT "To-do lista"
# Uvod u analizu podataka - Vježbe, Sedmica 3
# =============================================================
import os


# =============================================================
# DIO 1: TVOJ KOD
# =============================================================

def dodaj(zadaci, naziv, prioritet=2):
    """Dodaje novi zadatak u listu ako naziv nije prazan."""
    if not naziv:
        print("Naziv ne može biti prazan.")
        return
    zadaci.append({
        "naziv": naziv,
        "gotovo": False,
        "prioritet": prioritet
    })
    print("Zadatak uspješno dodat.")


def prikazi(zadaci):
    """Prikazuje sve zadatke sa njihovim statusom i prioritetom."""
    if not zadaci:
        print("Lista je prazna.")
        return

    print("\n--- LISTA OBAVEZA ---")
    for i, z in enumerate(zadaci, start=1):
        status = "x" if z["gotovo"] else " "
        print(f"{i}. [{status}] {z['naziv']}  (prioritet: {z['prioritet']})")
    print("---------------------")


def oznaci_gotovo(zadaci, broj):
    """Označava zadatak sa zadatim rednim brojem kao završen."""
    if not (1 <= broj <= len(zadaci)):
        print("Nepostojeći broj zadatka.")
        return False

    zadaci[broj - 1]["gotovo"] = True
    return True


def obrisi(zadaci, broj):
    """Uklanja zadatak sa liste na osnovu rednog broja."""
    if not (1 <= broj <= len(zadaci)):
        print("Nepostojeći broj zadatka.")
        return False

    obrisani = zadaci.pop(broj - 1)
    print(f"Obrisano: {obrisani['naziv']}")
    return True


def sacuvaj(zadaci, fajl):
    """Čuva zadatke u fajl u formatu: gotovo;prioritet;naziv"""
    with open(fajl, "w", encoding="utf-8") as f:
        for z in zadaci:
            gotovo_kod = "1" if z["gotovo"] else "0"
            f.write(f"{gotovo_kod};{z['prioritet']};{z['naziv']}\n")


def ucitaj(fajl):
    """Učitava zadatke iz fajla. Vraća praznu listu ako fajl ne postoji."""
    if not os.path.exists(fajl):
        return []

    zadaci = []
    with open(fajl, "r", encoding="utf-8") as f:
        for linija in f:
            linija = linija.strip()
            if not linija:
                continue
            dijelovi = linija.split(";", 2)
            if len(dijelovi) == 3:
                gotovo = (dijelovi[0] == "1")
                prioritet = int(dijelovi[1])
                naziv = dijelovi[2]
                zadaci.append({
                    "naziv": naziv,
                    "gotovo": gotovo,
                    "prioritet": prioritet
                })
    return zadaci


def statistika(zadaci):
    """Vraća ukupan broj, broj završenih i procenat urađenih zadataka."""
    ukupno = len(zadaci)
    if ukupno == 0:
        return 0, 0, 0

    zavrseni = len([z for z in zadaci if z["gotovo"]])
    procenat = round((zavrseni / ukupno) * 100, 1)

    return ukupno, zavrseni, procenat


def sortiraj_po_prioritetu(zadaci):
    """Vraća novu listu sortiranu prvo po statusu (nezavršeni prvi), pa po prioritetu."""
    return sorted(zadaci, key=lambda z: (z["gotovo"], z["prioritet"]))


# =============================================================
# DIO 2: DATI KOD - meni aplikacije (ne mijenjaj)
# =============================================================
# Fajl todo.txt se čuva u istom folderu kao ova skripta
FAJL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todo.txt")

MENI = """
========== TO-DO LISTA ==========
1 - Dodaj zadatak
2 - Prikaži listu
3 - Označi kao gotovo
4 - Obriši zadatak
5 - Sortiraj po prioritetu
6 - Statistika
0 - Sačuvaj i izađi"""


def unesi_broj(poruka):
    """Traži cijeli broj od korisnika. Vraća None ako unos nije broj."""
    try:
        return int(input(poruka))
    except ValueError:
        print("Molim unesi broj.")
        return None


def main():
    zadaci = ucitaj(FAJL)
    print(f"Učitano zadataka iz fajla: {len(zadaci)}")

    while True:
        print(MENI)
        izbor = input("Izbor: ").strip()

        if izbor == "1":
            naziv = input("Naziv zadatka: ").strip()
            prioritet = unesi_broj("Prioritet (1 = visok, 2 = srednji, 3 = nizak): ")
            if prioritet not in (1, 2, 3):
                print("Prioritet postavljen na 2 (srednji).")
                prioritet = 2
            dodaj(zadaci, naziv, prioritet)

        elif izbor == "2":
            prikazi(zadaci)

        elif izbor == "3":
            prikazi(zadaci)
            broj = unesi_broj("Broj zadatka koji je gotov: ")
            if broj is not None and oznaci_gotovo(zadaci, broj):
                print("Zadatak označen kao gotov.")

        elif izbor == "4":
            prikazi(zadaci)
            broj = unesi_broj("Broj zadatka za brisanje: ")
            if broj is not None:
                obrisi(zadaci, broj)

        elif izbor == "5":
            zadaci = sortiraj_po_prioritetu(zadaci)
            prikazi(zadaci)

        elif izbor == "6":
            ukupno, zavrseno, procenat = statistika(zadaci)
            print(f"Ukupno: {ukupno} | Završeno: {zavrseno} | Urađeno: {procenat}%")

        elif izbor == "0":
            sacuvaj(zadaci, FAJL)
            print("Lista je sačuvana. Doviđenja!")
            break

        else:
            print("Nepoznata opcija, pokušaj ponovo.")


if __name__ == "__main__":
    main()