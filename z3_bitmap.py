# =============================================================
# ZADATAK 3: Bitmap Message - istraži i nadogradi program
# Uvod u analizu podataka - Vježbe, Sedmica 3
# =============================================================
# a) Odgovori na pitanja (upiši odgovor kao komentar ispod pitanja).
#    Eksperimentiši: promijeni kod, pokreni, pogledaj šta se desi.
#
#    1. Šta se dešava ako korisnik unese prazan niz za poruku?
#       Odgovor: Program se odmah prekida zbog "sys.exit()" ili (ako se to ukloni) izbacuje grešku jer pokušava dijeliti sa nulom (indeksiranje poruke).
#
#    2. Da li je važno koji su znakovi (koji nisu razmak) u bitmapi?
#       Odgovor: Nije važno, svaki znak koji nije razmak (npr. tačka, zvjezdica, slovo) služi kao "puno" polje na koje će se ispisati slovo poruke.
#
#    3. Šta predstavlja varijabla i u petlji "for i, bit in enumerate(red)"?
#       Odgovor: Predstavlja indeks (poziciju) trenutnog znaka u tom redu teksta.
#
#    4. Šta se desi ako obrišeš (ili zakomentarišeš) print() na kraju
#       vanjske petlje (onaj koji prelazi u novi red)?
#       Odgovor: Cijela bitmapa bi se ispisala u jednoj dugoj liniji umjesto u obliku slike.
#
# b) Napravi vlastitu bitmapu (npr. srce) u varijabli BITMAPA_SRCE.
#    Koristi * za "puno" polje i razmak za "prazno".
#
# c) Nadogradi program:
#    - funkcija prikazi() treba da podrži obrnuti prikaz (obrnuto=True):
#      slova poruke na mjestu RAZMAKA, a razmak na mjestu znakova
#    - pitaj korisnika: koju bitmapu želi (1 = karta svijeta, 2 = srce)
#    - pitaj: obrnuti prikaz? (d/n)
#    - pitaj: velikim slovima? (d/n)  -> poruka.upper()
# =============================================================
import sys

# (!) Try changing this multiline string to any image you like:
# There are 68 periods along the top and bottom of this string:

bitmap = """
....................................................................
   **************   *  *** **  *      ******************************
  ********************* ** ** *  * ****************************** *
 **      *****************       ******************************
          *************          **  * **** ** ************** *
           *********            *******   **************** * *
            ********           ***************************  *
-        * **** ***         *************** ******  ** *
               ****  *         ***************   *** ***  *
                 ******         *************    **   **  *
                 ********        *************    *  ** ***
                   ********         ********          * *** ****
                   *********         ******  *        **** ** * **
                   *********         ****** * *           *** *   *
                     ******          ***** **             *****   *
                     *****            **** *            ********
                    *****             ****              *********
                    ****              **                 *******   *
                    ***                                       *    *
                    **     *                    *
...................................................................."""

# b) Bitmapa srceta
BITMAPA_SRCE = """
   ***       ***   
  *****     *****  
 *******   ******* 
*******************
*******************
 ***************** 
  ***************  
   *************   
    ***********    
     *********     
      *******      
       ***         
        *          
"""


def prikazi(bitmapa, poruka, obrnuto=False):
    """Ispisuje bitmapu popunjenu slovima poruke."""
    for red in bitmapa.splitlines():
        for i, znak in enumerate(red):
            if obrnuto:
                # Obrnuto: slova tamo gdje je bio razmak, razmak tamo gdje su znakovi
                if znak == ' ':
                    print(poruka[i % len(poruka)], end='')
                else:
                    print(' ', end='')
            else:
                # Standardni prikaz
                if znak == ' ':
                    print(' ', end='')
                else:
                    print(poruka[i % len(poruka)], end='')
        print()


# --- Glavni program -----------------------------------------
print('Unesi poruku koja će se prikazati u bitmapi.')
poruka = input('> ')
if poruka == '':
    sys.exit()

# c) Korisnički unosi za odabir opcija
izbor_bitmapa = input('Koju bitmapu želiš? (1 = karta svijeta, 2 = srce): ')
if izbor_bitmapa == '2':
    odabrana_bitmapa = BITMAPA_SRCE
else:
    odabrana_bitmapa = bitmap

odgovor_obrnuto = input('Obrnuti prikaz? (d/n): ').strip().lower()
obrnuto = (odgovor_obrnuto == 'd')

odgovor_velika = input('Velikim slovima? (d/n): ').strip().lower()
if odgovor_velika == 'd':
    poruka = poruka.upper()

print() # Prazan red prije ispisa
prikazi(odabrana_bitmapa, poruka, obrnuto=obrnuto)