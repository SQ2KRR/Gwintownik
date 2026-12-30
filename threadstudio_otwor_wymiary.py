"""Wymiary otworu gwintowanego w milimetrach. Bez zależności od FreeCAD.

Układ lokalny otworu: początek na czole materiału, oś +Z w głąb materiału.
"""
from threadstudio_jezyk import T, przecinek
from dataclasses import dataclass
from math import isfinite, radians, tan
from threadstudio_wymiary import METRYCZNE, wymiary

TYPY = ("Przelotowy", "Nieprzelotowy")
MODELE = ("Ze zwojami", "Ze zwojami FDM", "Pod gwintownik",
          "Pod wkręt w tworzywo", "Wkładka termiczna", "Gniazdo nakrętki")
ZWOJE = MODELE[:2]
DNA = ("Stożek 118°", "Płaskie")
MAKS_ZWOJOW = 30

# Wkładki ruthex (karta 3DJake, zestaw wierteł ruthex): otwór, długość wkładki.
WKLADKI = {"M2": (3.2, 4.0), "M2.5": (4.0, 5.7), "M3": (4.0, 5.7),
           "M4": (5.6, 8.1), "M5": (6.4, 9.5), "M6": (8.0, 12.7)}
# Nakrętka ISO 4032: rozwartość klucza s, wysokość m.
NAKRETKI = {"M2": (4, 1.6), "M2.5": (5, 2), "M3": (5.5, 2.4), "M4": (7, 3.2),
            "M5": (8, 4.7), "M6": (10, 5.2), "M8": (13, 6.8), "M10": (16, 8.4),
            "M12": (18, 10.8), "M14": (21, 12.8), "M16": (24, 14.8), "M20": (30, 18),
            "M24": (36, 21.5), "M30": (46, 25.6)}
# Otwór przejściowy ISO 273, szereg średni.
PRZEJSCIOWE = {"M2": 2.4, "M2.5": 2.9, "M3": 3.4, "M4": 4.5, "M5": 5.5, "M6": 6.6,
               "M8": 9, "M10": 11, "M12": 13.5, "M14": 15.5, "M16": 17.5, "M20": 22,
               "M24": 26, "M30": 33}
LUZ_GNIAZDA_MM = 0.15


@dataclass(frozen=True)
class ParametryOtworu:
    rodzina: str = "M"
    rozmiar: str = "M6"
    typ: str = "Nieprzelotowy"
    model: str = "Ze zwojami"
    dlugosc_mm: float = 10.0
    glebokosc_mm: float = 13.0
    gwint_na_wylot: bool = True
    dno: str = DNA[0]
    faza: bool = True
    podciecie: bool = False
    szerokosc_podciecia_mm: float = 1.0
    luz_podciecia_mm: float = 0.1
    luz_promieniowy_mm: float = 0.0
    lewy: bool = False


@dataclass(frozen=True)
class GeometriaOtworu:
    otwor_mm: float
    granica_mm: float
    podzialka_mm: float
    kat_deg: float
    dlugosc_mm: float
    glebokosc_mm: float
    stozek_mm: float = 0.0
    faza_mm: float = 0.0
    podciecie_mm: float = 0.0
    szerokosc_podciecia_mm: float = 0.0
    zwoje: bool = True
    przelotowy: bool = False
    gniazdo_s_mm: float = 0.0
    gniazdo_h_mm: float = 0.0


def wiertlo(rodzina: str, rozmiar: str) -> float:
    """Wiertło pod gwintownik: d − P dla M, średnica rdzenia dla pozostałych."""
    w = wymiary(rodzina, rozmiar)
    if rodzina == "M":
        return round(w.srednica_mm - w.podzialka_mm, 3)
    return round(w.rdzen_wew_mm, 3)


def dobierz_rozmiar(srednica_mm: float) -> str:
    """Rozmiar M dla narysowanego okręgu.

    Okrąg o średnicy nominalnej (Ø6) oznacza M6; każdy inny traktujemy
    jak otwór pod gwintownik (Ø5 → M6). Gwint zwykły ma pierwszeństwo.
    """
    zwykle = [n for n in METRYCZNE if "x" not in n]
    for nazwa in zwykle:
        if abs(METRYCZNE[nazwa][0] - srednica_mm) < 0.05:
            return nazwa
    return min(zwykle, key=lambda n: abs(wiertlo("M", n) - srednica_mm))


def nominalny(rodzina, rozmiar):
    """M8x1 → M8: wkładki, nakrętki i otwory przejściowe zależą tylko od średnicy."""
    if rodzina != "M":
        return None
    return f"M{wymiary(rodzina, rozmiar).srednica_mm:g}"


def _z_tabeli(tabela, p, co):
    klucz = nominalny(p.rodzina, p.rozmiar)
    if klucz not in tabela:
        dostepne = ", ".join(tabela)
        raise ValueError(T("{0}: tylko gwinty M ({1}).").format(co, dostepne))
    return tabela[klucz]


def luz_fdm(podzialka):
    # Druk FDM zawęża otwory; luz ograniczony, by nie przekroczyć ćwierci skoku.
    return round(min(0.15, 0.2 * podzialka), 3)


def wkladka(p):
    return _z_tabeli(WKLADKI, p, "Wkładka termiczna")


def _sprawdz_liczby(p: ParametryOtworu):
    liczby = (p.dlugosc_mm, p.glebokosc_mm, p.szerokosc_podciecia_mm,
              p.luz_podciecia_mm, p.luz_promieniowy_mm)
    if not all(isfinite(x) for x in liczby):
        raise ValueError(T("Wprowadź skończone wartości liczbowe."))
    if p.typ not in TYPY or p.model not in MODELE or p.dno not in DNA:
        raise ValueError(T("Nieobsługiwany typ otworu, model lub dno."))


def _zakres(p: ParametryOtworu, grubosc_mm: float):
    """Długość gwintu i głębokość otworu dla danej grubości materiału."""
    if p.typ == "Przelotowy":
        dlugosc = grubosc_mm if p.gwint_na_wylot else p.dlugosc_mm
        if not 0 < dlugosc <= grubosc_mm + 1e-6:
            raise ValueError(T("Materiał ma {0:.3f} mm. Ustaw długość gwintu do tej wartości.").format(grubosc_mm))
        return dlugosc, grubosc_mm
    if not p.glebokosc_mm < grubosc_mm:
        raise ValueError(T("Materiał ma tu {0:.3f} mm. Zmniejsz głębokość otworu lub wybierz Przelotowy.").format(grubosc_mm))
    if p.model in ZWOJE and not 0 < p.dlugosc_mm <= p.glebokosc_mm:
        raise ValueError(T("Gwint ({0:g} mm) nie zmieści się w otworze {1:g} mm. Pogłęb otwór.").format(p.dlugosc_mm, p.glebokosc_mm))
    return min(p.dlugosc_mm, p.glebokosc_mm), p.glebokosc_mm


def _luz(p, w):
    luz = max(p.luz_promieniowy_mm, luz_fdm(w.podzialka_mm)) if p.model == "Ze zwojami FDM" else p.luz_promieniowy_mm
    if not 0 <= luz < w.podzialka_mm / 4:
        raise ValueError(T("{0} wymaga luzu od 0 do poniżej {1:.5g} mm.").format(p.rozmiar, w.podzialka_mm/4))
    return luz


def _wiercenie(p, w, luz):
    if p.model in ZWOJE:
        return w.rdzen_wew_mm + 2 * luz
    if p.model == "Pod gwintownik":
        return wiertlo(p.rodzina, p.rozmiar) + 2 * luz
    if p.model == "Pod wkręt w tworzywo":
        if p.rodzina != "M":
            raise ValueError(T("Pod wkręt w tworzywo: tylko gwinty M."))
        return round(0.85 * w.srednica_mm, 2)
    if p.model == "Wkładka termiczna":
        return wkladka(p)[0]
    return _z_tabeli(PRZEJSCIOWE, p, "Gniazdo nakrętki")


def _srednice(p: ParametryOtworu):
    w = wymiary(p.rodzina, p.rozmiar)
    luz = _luz(p, w)
    granica = (w.granica_wew_mm or w.srednica_mm) + 2 * luz
    return w, _wiercenie(p, w, luz), granica


def _sprawdz_zwoje(dlugosc, podzialka, rozmiar):
    if dlugosc < podzialka:
        raise ValueError(T("{0} · gwint krótszy niż jeden zwój. Wydłuż go do {1:g} mm.").format(rozmiar, podzialka))
    if dlugosc / podzialka > MAKS_ZWOJOW:
        raise ValueError(T("{0} · ponad {1} zwojów. Skróć gwint do {2:g} mm lub wyłącz „Gwint na całej grubości”.").format(rozmiar, MAKS_ZWOJOW, MAKS_ZWOJOW*podzialka))


def _podciecie(p, dlugosc, glebokosc, granica, zwoje):
    if not p.podciecie or not zwoje:
        return 0.0, 0.0
    if p.typ != "Nieprzelotowy":
        raise ValueError(T("Podcięcie wymaga otworu nieprzelotowego."))
    if p.szerokosc_podciecia_mm <= 0:
        raise ValueError(T("Ustaw dodatnią szerokość podcięcia."))
    if dlugosc + p.szerokosc_podciecia_mm > glebokosc + 1e-6:
        raise ValueError(T("Brak miejsca na podcięcie. Pogłęb otwór do {0:g} mm.").format(dlugosc + p.szerokosc_podciecia_mm))
    if not 0 < p.luz_podciecia_mm < 2:
        raise ValueError(T("Ustaw głębokość podcięcia pod dnem zwoju od 0 do 2 mm."))
    return granica + 2 * p.luz_podciecia_mm, p.szerokosc_podciecia_mm


def _gniazdo(p, glebokosc):
    """Sześciokąt z luzem pod druk, od czoła; pod nim otwór przejściowy."""
    if p.model != "Gniazdo nakrętki":
        return 0.0, 0.0
    s, m = _z_tabeli(NAKRETKI, p, "Gniazdo nakrętki")
    wysokosc = m + 2 * LUZ_GNIAZDA_MM
    if wysokosc >= glebokosc:
        raise ValueError(T("Nakrętka ma {0:g} mm. Za mało materiału pod gniazdem: potrzeba ponad {1:g} mm.").format(m, wysokosc))
    return s + 2 * LUZ_GNIAZDA_MM, wysokosc


def _sprawdz_wkladke(p, glebokosc):
    if p.model == "Wkładka termiczna" and glebokosc < wkladka(p)[1]:
        raise ValueError(T("Wkładka {0} ma {1:g} mm. Pogłęb otwór lub weź materiał grubszy.").format(p.rozmiar, wkladka(p)[1]))


def _faza(p, otwor, granica, dlugosc):
    if not p.faza or p.model == "Gniazdo nakrętki":
        return 0.0
    # Pogłębienie 90° nieco ponad średnicę gwintu, żeby pierwszy zwój nie był ostry.
    gwintowany = p.model in MODELE[:3]      # zwoje teraz albo po gwintowniku
    srednica = max(granica * 1.05, granica + 0.2) if gwintowany else otwor + 0.8
    if p.model in ZWOJE and (srednica - otwor) / 2 >= dlugosc:
        raise ValueError(T("Za krótki gwint na fazę wejściową. Wydłuż gwint lub wyłącz fazę."))
    return srednica


def rozwiaz_otwor(p: ParametryOtworu, grubosc_mm: float) -> GeometriaOtworu:
    """Pełna geometria jednego otworu przy znanej grubości materiału na osi."""
    _sprawdz_liczby(p)
    w, otwor, granica = _srednice(p)
    dlugosc, glebokosc = _zakres(p, grubosc_mm)
    zwoje = p.model in ZWOJE
    if zwoje:
        _sprawdz_zwoje(dlugosc, w.podzialka_mm, p.rozmiar)
    _sprawdz_wkladke(p, glebokosc)
    slepy = p.typ == "Nieprzelotowy"
    # Wiertło 118°: wysokość stożka = r / tan(59°).
    stozek = otwor / 2 / tan(radians(59)) if slepy and p.dno == DNA[0] else 0.0
    podciecie, szerokosc = _podciecie(p, dlugosc, glebokosc, granica, zwoje)
    s, h = _gniazdo(p, glebokosc)
    return GeometriaOtworu(otwor, granica, w.podzialka_mm, w.kat_deg, dlugosc, glebokosc,
                           stozek, _faza(p, otwor, granica, dlugosc), podciecie, szerokosc,
                           zwoje, not slepy, s, h)


def opis(g: GeometriaOtworu, p: ParametryOtworu) -> str:
    fmt = lambda v: przecinek(f"{v:.3f}")
    if g.zwoje:
        wiersze = [T("Wiercenie Ø {0} mm   ·   {1} × {2}").format(fmt(g.otwor_mm), p.rozmiar, fmt(g.podzialka_mm)),
                   T("Gwint {0} mm   ·   otwór {1} mm").format(fmt(g.dlugosc_mm), fmt(g.glebokosc_mm))]
        if p.model == "Ze zwojami FDM":
            wiersze.append(T("Luz FDM {0} mm na stronę").format(fmt((g.granica_mm - wymiary(p.rodzina, p.rozmiar).srednica_mm) / 2)))
    else:
        wiersze = [T("{0} {1}   ·   otwór Ø {2} × {3} mm").format(T(p.model), p.rozmiar, fmt(g.otwor_mm), fmt(g.glebokosc_mm))]
    if p.model == "Wkładka termiczna":
        wiersze.append(T("Wkładka ruthex · długość {0} mm").format(fmt(wkladka(p)[1])))
    if g.gniazdo_s_mm:
        wiersze.append(T("Gniazdo 6-kąt S {0} × {1} mm (z luzem)").format(fmt(g.gniazdo_s_mm), fmt(g.gniazdo_h_mm)))
    if g.faza_mm:
        wiersze.append(T("Faza Ø {0} × 90°").format(fmt(g.faza_mm)))
    if g.podciecie_mm:
        wiersze.append(T("Podcięcie Ø {0} × {1} mm").format(fmt(g.podciecie_mm), fmt(g.szerokosc_podciecia_mm)))
    return "\n".join(wiersze)
