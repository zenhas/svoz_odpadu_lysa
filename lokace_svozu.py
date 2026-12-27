from collections.abc import Callable
from datetime import datetime

from icalendar import Calendar, Event

from streets import *


class LokaceSvozu:
    """
    Reprezentuje konkrétní seznam lokaci a predikát, který udává, kdy v daném místě probíhá svoz

    Args:
        predicate (Callable[datetime, bool): Pokud je predikát vyhodnocen na true, svoz v dané oblasti pro dané datum probíhá
        locations (list[str]): Seznam lokací ve kterých svoz probíhá, pokud je predicate vyhodnocen na true
    """

    def __init__(self, predicate: Callable[[datetime], bool], locations: list[str]):
        self.predicate = predicate
        self.locations = locations
'''
lokace_svozu_plast = [
    #POZOR! kazdy prvni lichy a sudy tyden v mesici, ne kazdy sudy a lichy tyden jak rika letak s odpady! Barevna kolecka v letaku jsou OK.
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 0, litovel_lokace_plast_0),https://www.zoho.com/toolkit/ics-file.html
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 2 and date.weekday() == 0 and 
                            date != datetime(2025,5,26) or date == datetime(2025,5,27), litovel_lokace_plast_1),
    #zacatek treti tyden v roce v pondeli, kazdy ctvrty tyden
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 0, 'Březové'),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 0, 'Chořelice'),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 0, ['Nasobůrky', 'Víska']),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 0, 'Rozvadovice'),
    #zacatek druhy tyden v roce v pondeli, kazdy ctvrty tyden
    LokaceSvozu(lambda date: (date.isocalendar().week % 4 == 2 and date.weekday() == 4 and date not in 
                                [datetime(2025,7,25), datetime(2025,8,22), datetime(2025,9,19)]) or
                              date in [datetime(2025,7,23), datetime(2025,8,20),datetime(2025,9,17)], ['Savín', 'Nová Ves', 'Chudobín', 'Tři Dvory', 'Myslechovice']),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 0, 'Unčovice')
]

'''
# každý lichý týden ve středu
# V zimních měsících svoz probíhá jen při vhodných klimatických podmínkách (pokud nemrzne).
lokace_svozu_bio = [
    LokaceSvozu(lambda date: date.isocalendar().week % 2 != 0 and date.weekday() == 2, all_streets['Lysa']),
    LokaceSvozu(lambda date: date.isocalendar().week % 2 != 0 and date.weekday() == 2, mistni_casti)
]

# Plast a papir od 2027: kazdy ctvrty (lichy) tyden, pondeli oblast A, utery oblast B, streda oblast C.
# Na prelomu roku 2026/2027 jsou dva liche tydny po sobe (53. tyden 2026 plast, 1. tyden 2027 papir),
# proto je v roce 2027 papir v tydnech %4 == 1 a plast v tydnech %4 == 3.
# Svozy do konce roku 2026 zustavaji podle puvodniho rozpisu: utery oblast A, streda zbytek mesta (B + C).
ZMENA_ROKU = datetime(2027, 1, 1)
# ulice, ktere se od 2027 presunuly do oblasti A; do konce 2026 se svazely ve stredu
presun_do_oblasti_A = ['Ke Karlovu', 'K Závodišti (křížení Ke Karlovu)']

lokace_svozu_plast = [
    # do konce roku 2026 (posledni svozy 29. a 30. 12. 2026)
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 1 and date.weekday() == 1 and date < ZMENA_ROKU, [s for s in lysa_lokace_plast_0 if s not in presun_do_oblasti_A]),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 1 and date.weekday() == 2 and date < ZMENA_ROKU, lysa_lokace_plast_1 + lysa_lokace_plast_2 + presun_do_oblasti_A),
    # od roku 2027
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 0 and date >= ZMENA_ROKU, lysa_lokace_plast_0),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 1 and date >= ZMENA_ROKU, lysa_lokace_plast_1),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 2 and date >= ZMENA_ROKU, lysa_lokace_plast_2)
]

lokace_svozu_papir = [
    # do konce roku 2026
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 1 and date < ZMENA_ROKU, [s for s in lysa_lokace_papir_0 if s not in presun_do_oblasti_A]),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 3 and date.weekday() == 2 and date < ZMENA_ROKU, lysa_lokace_papir_1 + lysa_lokace_papir_2 + presun_do_oblasti_A),
    # od roku 2027 (prvni svoz 4., 5. a 6. 1. 2027)
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 1 and date.weekday() == 0 and date >= ZMENA_ROKU, lysa_lokace_papir_0),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 1 and date.weekday() == 1 and date >= ZMENA_ROKU, lysa_lokace_papir_1),
    LokaceSvozu(lambda date: date.isocalendar().week % 4 == 1 and date.weekday() == 2 and date >= ZMENA_ROKU, lysa_lokace_papir_2)
]

# každý sudý týden v měsíci, úterý až pátek
lokace_svozu_smes = [
    LokaceSvozu(lambda date: date.isocalendar().week % 2 == 0 and date.weekday() == 1, lysa_lokace_smes_0),
    LokaceSvozu(lambda date: date.isocalendar().week % 2 == 0 and date.weekday() == 2, lysa_lokace_smes_1),
    LokaceSvozu(lambda date: date.isocalendar().week % 2 == 0 and date.weekday() == 3, lysa_lokace_smes_2),
    LokaceSvozu(lambda date: date.isocalendar().week % 2 == 0 and date.weekday() == 4, lysa_lokace_smes_3)
]
