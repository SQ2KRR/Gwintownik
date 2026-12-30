"""Diagnostyka na żądanie. Nie zapisuje historii ani danych dokumentu."""
from threadstudio_jezyk import T

WERSJA = "0.8"


def raport(p, status: str, wersja: str, powierzchnia: bool) -> str:
    zrodlo = T("Powierzchnia") if powierzchnia else {
        "Walek": "Walec zewnętrzny", "Rurka": "Rura zewnętrzna",
        "Tuleja": "Rura wewnętrzna", "Otwor slepy": "Walec z otworem ślepym"
    }[p.operacja]
    zrodlo = T(zrodlo)
    wiersze = [f"Gwintownik {WERSJA} · FreeCAD {wersja}", status,
               f"{zrodlo} · {p.rozmiar} · {T(p.reprezentacja)}",
               T("Długość gwintu {0:g} mm · luz {1:g} mm").format(p.dlugosc_mm, p.luz_promieniowy_mm),
               T("Kierunek lewy") if p.lewy else T("Kierunek prawy")]
    if not powierzchnia:
        wiersze.append(T("Wysokość {0:g} mm").format(p.wysokosc_mm))
        if p.operacja != "Walek":
            wiersze.append(T("Średnica dodatkowa {0:g} mm").format(p.srednica_dodatkowa_mm))
        if p.operacja == "Otwor slepy":
            wiersze.append(T("Głębokość {0:g} mm").format(p.glebokosc_mm))
    return "\n".join(wiersze)
