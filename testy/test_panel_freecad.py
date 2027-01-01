"""Test panelu i dokumentacji w prawdziwym oknie FreeCAD.

Uruchom w konsoli Pythona FreeCAD:
    exec(open(r"<ścieżka do Mod>/Gwintownik/testy/test_panel_freecad.py", encoding="utf-8").read())
Tworzy osobny dokument „TestPanelu”; nie dotyka Twoich plików.
Dokumentację otworu i gwint na wałku sprawdza test_dokumentacja_freecad.py, który nie potrzebuje okna.
"""
import FreeCAD as App
import FreeCADGui as Gui
import threadstudio_dokumentacja as dokumentacja
import threadstudio_dokumentacja_wspolna as wspolna
import threadstudio_panel as panele
from threadstudio_panel_otworu import pokaz_panel_otworu
from threadstudio_panel_wspolny import Galeria, OpisOpcji, PrzelacznikTrybu, bez_podpowiedzi
try:
    from PySide import QtCore, QtWidgets
except ImportError:
    from PySide6 import QtCore, QtWidgets

V = App.Vector
wyniki = []


def sprawdz(nazwa, warunek, szczegoly=""):
    wyniki.append((nazwa, bool(warunek)))
    print(("OK    " if warunek else "BŁĄD  ") + nazwa + (f" · {szczegoly}" if szczegoly else ""))


def _kontener():
    QtWidgets.QApplication.processEvents()
    return panele._dok().widget()


def _sekcje(kontener):
    return [s for s in kontener.findChildren(QtWidgets.QToolButton, "sekcja")]


def standard_panelu(nazwa):
    """Te same elementy w każdym widoku: tryb, krok z rysunkami, opis opcji, komplet podpowiedzi w obu trybach."""
    kontener = _kontener()
    tryb = kontener.findChild(PrzelacznikTrybu)
    sprawdz(f"{nazwa}: przełącznik trybu, lista z rysunkami i opis opcji",
            tryb is not None and kontener.findChild(Galeria) is not None and kontener.findChild(OpisOpcji) is not None)
    tryb.setChecked(False)
    QtWidgets.QApplication.processEvents()
    sprawdz(f"{nazwa}: tryb prosty chowa sekcje zaawansowane", _sekcje(kontener) and all(s.isHidden() for s in _sekcje(kontener)))
    sprawdz(f"{nazwa}: tryb prosty, każda kontrolka ma podpowiedź", not bez_podpowiedzi(kontener), str(bez_podpowiedzi(kontener)))
    tryb.setChecked(True)
    for sekcja in _sekcje(kontener):
        sekcja.setChecked(True)
    QtWidgets.QApplication.processEvents()
    sprawdz(f"{nazwa}: tryb zaawansowany pokazuje sekcje", all(not s.isHidden() for s in _sekcje(kontener)))
    sprawdz(f"{nazwa}: tryb zaawansowany, każda kontrolka ma podpowiedź", not bez_podpowiedzi(kontener), str(bez_podpowiedzi(kontener)))
    tryb.setChecked(False)


def opis_po_najechaniu():
    panel = panele.pokaz_panel()
    kontener = _kontener()
    opis = kontener.findChild(OpisOpcji)
    QtWidgets.QApplication.sendEvent(panel.wysokosc, QtCore.QEvent(QtCore.QEvent.Enter))
    sprawdz("opis opcji pokazuje nazwę i podpowiedź pola pod kursorem",
            panel.wysokosc.toolTip() in opis.tresc.text() and "<b>" in opis.tresc.text(), opis.tresc.text()[:90])


def dokumentacja_gwintu(doc):
    panel = panele.pokaz_panel()
    sprawdz("bez gwintu dokumentacja mówi, czego brakuje", dokumentacja.pokaz(panel) is None and panel.status.text().startswith("▲"))
    panel.wysokosc.setValue(16)
    obj = panel.utworz_bryle()
    sprawdz("gwint M12 z panelu", obj is not None and obj.Shape.isValid(), panel.status.text())
    d = dokumentacja.dokument(obj)
    nazwy = [n for n, _ in d.parametry]
    sprawdz("dokument: jedna część i tabela wymiarów gwintu", len(d.czesci) == 1 and nazwy[:2] == ["Średnica znamionowa", "Podziałka"]
            or len(d.czesci) == 1 and len(nazwy) > 8, str(nazwy[:4]))
    sprawdz("dokument: przekrój idzie przez oś gwintu", d.ciecie is not None and abs(d.ciecie[1].z) < 1e-6)
    widoki = wspolna.obrazy(d, (900, 600))
    sprawdz("widoki: bryła i wnętrze, bez rozstrzelenia jednej części",
            {"zlozenie", "wnetrze"} <= set(widoki) and "rozstrzelony" not in widoki and widoki["zlozenie"].width() == 900)
    sprawdz("po rysowaniu wraca dokument użytkownika", App.ActiveDocument is doc, App.ActiveDocument.Name)
    tresc = wspolna.tresc_html(d, {"zlozenie": "a", "wnetrze": "b", "ciecie_brylowe": widoki["ciecie_brylowe"]})
    sprawdz("treść: tytuł, wymiary i uwagi, bez pustych rozdziałów",
            obj.Label in tresc and "<table" in tresc and tresc.count("<h2>") == 5, f"rozdziałów {tresc.count('<h2>')}")


def uruchom():
    doc = App.newDocument("TestPanelu")
    pokaz_panel_otworu(None, None, True)
    standard_panelu("otwór")
    panele.pokaz_panel()
    standard_panelu("gwint zewnętrzny")
    panele.pokaz_panel(wewnetrzny=True)
    standard_panelu("tuleja")
    opis_po_najechaniu()
    dokumentacja_gwintu(doc)
    dobre = sum(ok for _, ok in wyniki)
    print(f"\nGwintownik · panel: {dobre}/{len(wyniki)} OK")
    return dobre == len(wyniki)


uruchom()
