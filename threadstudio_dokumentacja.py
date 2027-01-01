# SPDX-License-Identifier: MIT
"""Dokumentacja gwintu albo otworu: widoki z modelu, przekrój przez oś, wymiary i uwagi do druku."""
from threadstudio_jezyk import T, przecinek
import FreeCAD as App
import threadstudio_dokumentacja_wspolna as wspolna
from threadstudio_diagnostyka import WERSJA
from threadstudio_wymiary import wymiary
try:
    from PySide import QtWidgets
except ImportError:
    from PySide6 import QtWidgets

# Właściwości cech bez własnego opisu dostają nazwę z panelu; reszta ma opis wpisany przy właściwości.
NAZWY = {
    "Rodzina": T("Rodzina"), "Rozmiar": T("Rozmiar"), "Typ": T("Otwór"), "Model": T("Model"), "Operacja": T("Rodzaj bryły"),
    "Reprezentacja": T("Model"), "Wysokosc": T("Wysokość bryły"), "DlugoscGwintu": T("Długość gwintu"),
    "GlebokoscOtworu": T("Głębokość otworu"), "GwintNaWylot": T("Gwint na całej grubości"), "Dno": T("Dno"),
    "Faza": T("Faza wejściowa 45°"), "Podciecie": T("Podcięcie za gwintem"), "SzerokoscPodciecia": T("Szerokość podcięcia"),
    "LuzPodciecia": T("Pod dnem zwoju"), "LuzPromieniowy": T("Luz promieniowy"), "Lewy": T("Lewy"),
    "SrednicaDodatkowa": T("Średnica otworu"), "Modelowany": T("Ze zwojami"), "GruboscScianki": T("Ścianka"),
    "ProcentRdzenia": T("Ø otworu / rdzeń"), "AutoFaza": T("Faza wejściowa 45°"), "Rowek": T("Rowek za gwintem"),
    "SzerokoscRowka": T("Szerokość rowka"), "LuzRowka": T("Pod dnem zwoju"), "Odsuniecie": T("Odsunięcie"),
    "OdPoczatku": T("Od początku osi"), "PrzesuniecieU": T("Wzdłuż U"), "PrzesuniecieV": T("Wzdłuż V"),
}
# Dane robocze cechy, które nic nie mówią wykonawcy.
POMIJANE = ("WersjaDanych", "DoborSrednicy", "Powierzchnia", "Label2")


def _mm(wartosc):
    return przecinek(f"{wartosc:.3f}".rstrip("0").rstrip(".")) + " mm"


def _cecha(panel):
    """Cecha gwintu, którą panel edytuje albo właśnie utworzył."""
    obj = getattr(panel, "edytowany", None) or getattr(panel, "ostatni_wynik", None)
    try:
        return obj if obj is not None and obj.Document is not None and hasattr(obj, "Rodzina") else None
    except ReferenceError:
        return None      # cechę usunięto z dokumentu już po utworzeniu


def _wymiary_gwintu(obj):
    w = wymiary(obj.Rodzina, obj.Rozmiar)
    return [(T("Średnica znamionowa"), _mm(w.srednica_mm)), (T("Podziałka"), _mm(w.podzialka_mm)),
            (T("Średnica rdzenia śruby"), _mm(w.rdzen_zew_mm)), (T("Średnica otworu nakrętki"), _mm(w.rdzen_wew_mm)),
            (T("Kąt zarysu"), przecinek(f"{w.kat_deg:g}") + "°")]


def _ustawienia(obj):
    # Wartości list wyboru są zapisane po polsku, więc tłumaczymy je dopiero tutaj.
    return [(opis, T(wartosc)) for opis, wartosc in wspolna.parametry_obiektu(obj, ("Gwintownik",), POMIJANE, NAZWY)]


def _os_gwintu(obj, body):
    """(punkt, kierunek) osi w układzie globalnym albo None, gdy położenie wynika ze szkicu."""
    globalne = body.getGlobalPlacement()
    polozenia = list(getattr(obj, "Polozenia", []))
    if polozenia:
        return globalne.multVec(polozenia[0].Base), globalne.Rotation.multVec(polozenia[0].Rotation.multVec(App.Vector(0, 0, 1)))
    if hasattr(obj, "Operacja"):      # nowa bryła: oś gwintu to oś Z jej Body
        return globalne.Base, globalne.Rotation.multVec(App.Vector(0, 0, 1))
    return None


def _ciecie(obj, body):
    """Płaszczyzna przekroju przez oś gwintu. Zwykłe cięcie przez środek bryły mogłoby ominąć otwór przy krawędzi."""
    os_gwintu = _os_gwintu(obj, body)
    if os_gwintu is None:
        return None
    punkt, kierunek = os_gwintu
    do_oka = App.Vector(*wspolna.KIERUNEK).negative()
    normalna = do_oka - kierunek * do_oka.dot(kierunek)       # w stronę patrzącego, prostopadle do osi
    if normalna.Length < 1e-6:
        normalna = kierunek.cross(App.Vector(1, 0, 0))
    return punkt, normalna.normalize()


def dokument(obj):
    body = obj.getParentGeoFeatureGroup()
    uwagi = [T("Model sprawdzony tylko w programie. Przed serią wydrukuj próbkę i sprawdź pasowanie ze śrubą albo nakrętką."),
             T("Luz promieniowy nie zastępuje tolerancji normowej.")]
    if getattr(obj, "Model", "") in ("Pod wkręt w tworzywo", "Wkładka termiczna"):
        uwagi.append(T("Średnica otworu jest orientacyjna i zależy od tworzywa oraz producenta wkładki."))
    return wspolna.Dokument(
        tytul=f"{body.Label} · {obj.Label}", podtytul=f"Gwintownik {WERSJA}",
        opis=T("Gwint {0}, rodzina {1}.").format(obj.Rozmiar, obj.Rodzina),
        czesci=wspolna.czesci_z_obiektow([body], tylko_widoczne=False),
        parametry=_wymiary_gwintu(obj) + _ustawienia(obj), uwagi=uwagi, ciecie=_ciecie(obj, body))


def pokaz(panel):
    obj = _cecha(panel)
    if obj is None:
        panel.status.setText(T("▲ Najpierw utwórz gwint albo zaznacz go w drzewie i wybierz „Edytuj”. Dokumentacja opisuje gotową cechę."))
        return None
    return wspolna.pokaz(dokument(obj))


def przycisk_dokumentacji(panel):
    przycisk = QtWidgets.QPushButton(T("Dokumentacja…"))
    przycisk.setToolTip(T("Rysunek bryły z gwintem, przekrój przez oś, wymiary i uwagi do druku. Zapis do PDF albo HTML."))
    przycisk.clicked.connect(lambda *_: pokaz(panel))
    return przycisk
