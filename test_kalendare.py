"""Nezavisly test vygenerovanych kalendaru: ocekavane terminy z aktualniho rozpisu svozu
(Listy Lysa nad Labem 12/2026, resources/20261227 - Listy 12-2026.jpg a web mesta
https://www.mestolysa.cz/cs/aktuality/svoz-odpadu-v-roce-2027-u-rodinnych-domu.html, prepis rucne) vs. .ics v adresari calendars/.
Kontroluji se jen terminy od zacatku platnosti rozpisu (OD); starsi terminy v kalendarich se ignoruji.
Pri zmene rozpisu upravte seznamy ulic, OD/DO a pravidla v expected().

Spusteni: python3 test_kalendare.py [cesta k repozitari]"""
import os, re, sys
from datetime import date, timedelta
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
# obdobi platnosti aktualniho rozpisu
OD = date(2027, 1, 1)
DO = date(2028, 1, 1)
MAP = {'K Bažantnici': 'K bažantnici', 'U Křížku': 'U křížku', 'K Závodišti': 'K Závodišti (křížení Ke Karlovu)',
       'náměstí Bedřicha Hrozného': 'Náměstí B. Hrozného'}
sp = lambda s: {MAP.get(x.strip(), x.strip()) for x in s.split(',')}
# --- prepis letaku ---
B = sp("Alešova, Blahoslavova, Brandlova, Braunova, Cihelna, Čapkova, Čechova, Čelakovského, Dvorecká, Dvořákova, Fibichova, Havlíčkovo náměstí, Janulova, K Bažantnici, Kaprova, Ke Kovoně, Ke Střelnici, Kpt. Jaroše, Kupkova, Máchova, Masarykova, Muchova, Na Rybníčku, náměstí Bedřicha Hrozného, Příčná, Raisova, Riegrova, Sojovická, Stržiště, Tyršova, U Braňky, U Cihelny, U Křížku, V Olších, V Polích, Vodákova, Vojanova, Za Zámkem")
A = sp("Litol, Dvorce, Byšičky, Řehačka, Ke Karlovu, K Závodišti")
C_EXPL = sp("9. května, 28. října, Brigádnická, Československé armády, Hrabanov, Husovo náměstí, Jahodová, Jaromírovy sady, Jedličkova, K Milovicům, K Šibáku, Ke Skále, Ke Vrutici, Klicperova, Komenského, Legionářská, Lipová, Lom, Luční, Mánesova, Mladá, Na Homolce, Na Mlíčníku, Na Písku, Na Výsluní, náměstí Bedřicha Hrozného, Okrsek, Pivovarská, Pod Klášterem, Poděbradova, Průmyslová, Přemyslova, Resslova, Růžová, Rybízová, Sadová, Sídliště, Skupova, Slunéčkova, Smetanova, Sokolská, Šafaříkova, Šípková, Školní náměstí, Škrétova, Šmeralova, Šporkova, Třebízského, Třešňová, Tylova, U Dráhy, U Okrouhlíku, U Stadionu, U Vodárny, V Zátiší, Veleslavínova, Ve Skále, Za Koncem, Za Pávem, Zahradní, Zámecká, Žižkova")
SMES = {1: sp("Alešova, Blahoslavova, Brandlova, Braunova, Cihelna, Čapkova, Čechova, Čelakovského, Dvorecká, Dvořákova, Fibichova, Havlíčkovo náměstí, Hrabanov, Janulova, Jaromírovy sady, K Bažantnici, Kaprova, Ke Karlovu, Ke Kovoně, K Závodišti, Ke Skále, Ke Střelnici, Kpt. Jaroše, Kupkova, Lom, Máchova, Masarykova, Muchova, Na Rybníčku, náměstí Bedřicha Hrozného, Pod Klášterem, Příčná, Raisova, Riegrova, Sadová, Sojovická, Stržiště, Šporkova, Tyršova, U Braňky, U Cihelny, U Křížku, V Olších, V Polích, Ve Skále, Vojanova, Vodákova, Za Zámkem, Zámecká, Zámek, Žižkova"),
        2: sp("Byšičky, Řehačka, Dvorce, Brigádnická, Karlov, Klicperova, Lipová, Mladá, Na Mlíčníku, Na Výsluní, Okrsek, Poděbradova, Průmyslová, Růžová, Skupova, Tylova, U Okrouhlíku, V Zátiší, Za Koncem"),
        3: sp("Litol, 28. října, 9. května, Boženy Němcové, Brožíkova, Československé armády, Dobrovského sady, Dohalského, Dolejší, Družstevní, Dukelská, Fuksova, Gen. Přikryla, Havlínova, Hořejší, Husova, Husovo náměstí, Jahodová, Járy Cimrmana, Jedličkova, Jiráskova, K Borku, K Šibáku, Kafkova, Ke Vrutici, Kollárova, Komenského, Králíčkova, Krátká, Křižíkova, Legionářská, Lidická, Mánesova, Mírová, Na Brůdku, Na Písku, Na Staré vsi, Na Vlečce, Na Vysoké mezi, Na Zemské stezce, Nerudova, Nová, Olbrachtova, Palackého, Pivovarská, Přemyslova, Resslova, Rybízová, Seifertova, Slunéčkova, Smetanova, Sokolovská, Sokolská, Spojovací, Šafaříkova, Šípková, Školní náměstí, Škrétova, Škroupova, Šmeralova, Švermova, Třebízského, Třešňová, U Dráhy, U Nadjezdu, U Nové hospody, U Stadionu, Ve Vilách, Ve Višňovce, Veleslavínova, Vichrova, Vojáčkova, Vrchlického, Za Kruhovkou, Za Labem, Zahradní"),
        4: sp("K Milovicům, Luční, Na Homolce, Okružní, Sídliště, U Vodárny, Za Pávem")}
KIND = {'Směsný odpad': 'smes', 'Plast': 'plast', 'Papír': 'papir', 'Bioodpad': 'bio'}

def parse(text):
    ev = set()
    for summ, d in re.findall(r'SUMMARY:(.*?) svoz - .*?\r?\nDTSTART;VALUE=DATE:(\d{8})', text):
        ev.add((date(int(d[:4]), int(d[4:6]), int(d[6:])), KIND[summ]))
    return ev

cal_dir = os.path.join(REPO, 'calendars')
streets = sorted(f[:-4] for f in os.listdir(cal_dir) if f.endswith('.ics'))
# pokryti
leaflet_all = A | B | C_EXPL | set().union(*SMES.values())
chybejici = sorted(leaflet_all - set(streets))
print('ulice v letaku bez .ics:', chybejici)
print('.ics ulice, ktere letak vyslovne neuvadi (=> oblast C):', sorted(set(streets) - leaflet_all))

def expected(st):
    ev = set(); d = OD
    while d < DO:
        w, wd = d.isocalendar()[1], d.weekday()
        if w % 2 == 0 and wd in (1, 2, 3, 4) and st in SMES[wd]: ev.add((d, 'smes'))
        if w % 2 == 1 and wd == 2: ev.add((d, 'bio'))
        days = set()
        if st in A: days.add(0)
        if st in B: days.add(1)
        if st not in A and (st not in B or st in C_EXPL): days.add(2)   # C = ostatni ulice
        if wd in days and w % 4 == 1: ev.add((d, 'papir'))
        if wd in days and w % 4 == 3: ev.add((d, 'plast'))
        d += timedelta(1)
    return ev

chyby = len(chybejici)
for st in streets:
    gen = {e for e in parse(open(os.path.join(cal_dir, f'{st}.ics'), encoding='utf-8').read()) if OD <= e[0] < DO}
    exp = expected(st)
    if gen != exp:
        chyby += 1
        print(f'{st}:\n   navic {sorted(gen - exp)}\n   chybi {sorted(exp - gen)}')
print(f'zkontrolovano {len(streets)} kalendaru ({OD} az {DO - timedelta(1)}), chybnych: {chyby}')
sys.exit(1 if chyby else 0)
