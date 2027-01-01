"""Test dokumentacji otworu i gwintu na wałku w FreeCAD, także bez okna.

Uruchom w konsoli Pythona FreeCAD:
    exec(open(r"<ścieżka do Mod>/Gwintownik/testy/test_dokumentacja_freecad.py", encoding="utf-8").read())
Tworzy osobny dokument „TestDokumentacji”; nie dotyka Twoich plików.
"""
import re
from types import SimpleNamespace

import FreeCAD as App
import threadstudio_dokumentacja as dokumentacja
from threadstudio_jezyk import T
from threadstudio_otwor import utworz_otwor
from threadstudio_otwor_wymiary import ParametryOtworu
from threadstudio_powierzchnia import rozpoznaj, utworz_na_walcu
from threadstudio_wskazanie import Wskazanie, uklad

V = App.Vector
wyniki = []


def sprawdz(nazwa, warunek, szczegoly=""):
    wyniki.append((nazwa, bool(warunek)))
    print(("OK    " if warunek else "BŁĄD  ") + nazwa + (f" · {szczegoly}" if szczegoly else ""))


def dokumentacja_otworu(doc):
    body = doc.addObject("PartDesign::Body", "Plyta")
    pudlo = body.newObject("PartDesign::AdditiveBox", "Plytka")
    pudlo.Length, pudlo.Width, pudlo.Height = 60, 40, 10
    doc.recompute()
    # Otwór przy krawędzi: zwykłe cięcie przez środek płyty by go ominęło.
    wsk = Wskazanie(body, pudlo, polozenia=(uklad(V(8, 8, 10), V(0, 0, -1)),))
    obj = utworz_otwor(wsk, ParametryOtworu(rozmiar="M5", dlugosc_mm=6, glebokosc_mm=8))
    d = dokumentacja.dokument(obj)
    punkt, normalna = d.ciecie
    sprawdz("otwór: przekrój przechodzi przez jego oś, a nie przez środek płyty",
            abs(punkt.x - 8) < 1e-6 and abs(punkt.y - 8) < 1e-6 and abs(normalna.z) < 1e-6, f"{punkt} {normalna}")
    nazwy = [nazwa for nazwa, _ in d.parametry]
    oczekiwane = {T("Podziałka"), T("Długość gwintu"), T("Głębokość otworu"), T("Dno")}
    sprawdz("otwór: wymiary gwintu i ustawienia mają nazwy z panelu", oczekiwane <= set(nazwy), str(nazwy))
    surowe = [n for n in nazwy if re.search(r"[a-ząęłńóśźż][A-ZĄĘŁŃÓŚŹŻ]", n)]
    sprawdz("otwór: żadna pozycja nie jest surową nazwą właściwości", not surowe, str(surowe))
    sprawdz("otwór: część to całe Body z otworem", len(d.czesci) == 1 and abs(d.czesci[0].bryla.Volume - obj.Shape.Volume) < 1e-6)
    sprawdz("przycisk dokumentacji bierze edytowaną cechę", dokumentacja._cecha(SimpleNamespace(edytowany=obj, ostatni_wynik=None)) is obj)


def gwint_na_walcu_w_kazdym_jezyku(doc):
    """Nazwa właściwości „Powierzchnia” była tłumaczona, więc po angielsku i rosyjsku gwint na wałku się nie tworzył."""
    body = doc.addObject("PartDesign::Body", "Walek")
    walec = body.newObject("PartDesign::AdditiveCylinder", "Walec")
    walec.Radius, walec.Height = 6, 20
    doc.recompute()
    sciana = next(f"Face{i + 1}" for i, s in enumerate(walec.Shape.Faces) if s.Surface.TypeId == "Part::GeomCylinder")
    obj = utworz_na_walcu((body, walec, sciana, rozpoznaj(walec, sciana)), "M", "M12", 10, 0, False, False)
    sprawdz("gwint na wałku ma właściwość Powierzchnia w każdym języku", "Powierzchnia" in obj.PropertiesList and obj.Shape.isValid())
    d = dokumentacja.dokument(obj)
    sprawdz("gwint na wałku: dokument bez własnej płaszczyzny tnie przez środek bryły", d.ciecie is None and len(d.czesci) == 1)


def uruchom():
    doc = App.newDocument("TestDokumentacji")
    dokumentacja_otworu(doc)
    gwint_na_walcu_w_kazdym_jezyku(doc)
    dobre = sum(ok for _, ok in wyniki)
    print(f"\nGwintownik · dokumentacja: {dobre}/{len(wyniki)} OK")
    return dobre == len(wyniki)


uruchom()
