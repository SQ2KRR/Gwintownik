"""Wspólny wygląd paneli STUDIO · Precision 01.

Jeden arkusz i te same fabryki kontrolek dla wszystkich paneli Gwintownik,
żeby gwint na bryle, na powierzchni i otwór gwintowany wyglądały jednakowo.
"""
from threadstudio_jezyk import T

from functools import lru_cache

from threadstudio_panel_wspolny import dodaj_rysunki, oznacz_krok

try:
    from PySide import QtCore, QtGui, QtWidgets
    from PySide.QtCore import Qt
except ImportError:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt

NAZWA_PANELU = "ThreadStudioPanel"


def wlasny(k):
    """Elementy, których nie opisuje wspólny arkusz (threadstudio_wyglad.py)."""
    return f"""
QLabel#naglowek {{ font-weight: 600; }}
QLabel#wymiary {{ border-left: 3px solid {k['akcent']}; padding: 6px 8px; background: {k['zaglebienie']}; border-radius: 4px; }}
QLabel#zrodlo {{ border: 1px dashed {k['akcent']}; padding: 6px 8px; border-radius: 4px; }}
"""


def zwezaj(pole):
    """Najdłuższa pozycja listy nie rozpycha panelu; po rozwinięciu widać ją całą."""
    pole.setSizeAdjustPolicy(QtWidgets.QComboBox.AdjustToMinimumContentsLengthWithIcon)
    pole.setMinimumContentsLength(12)
    pole.view().setTextElideMode(Qt.ElideNone)
    return pole


class OpisWymiarow(QtWidgets.QLabel):
    """Ramka z wymiarami; pusta znika, zamiast zostawiać pasek bez treści."""

    def __init__(self):
        super().__init__()
        self.setObjectName("wymiary")
        self.setWordWrap(True)
        self.hide()

    def setText(self, tekst):
        super().setText(tekst)
        self.setVisible(bool(tekst))

    def clear(self):
        self.setText("")


def lista(wartosci):
    pole = zwezaj(QtWidgets.QComboBox())
    for nazwa, kod in wartosci:
        pole.addItem(T(nazwa), kod)
    return pole


def liczba(wartosc, minimum=.01, maksimum=1000):
    pole = QtWidgets.QDoubleSpinBox()
    pole.setDecimals(3)
    pole.setRange(minimum, maksimum)
    pole.setSuffix(" mm")
    pole.setValue(wartosc)
    return pole


def sekcja(tytul):
    """Zwijana część z ustawieniami zaawansowanymi. W trybie prostym panel chowa ją całą."""
    guzik = QtWidgets.QToolButton()
    guzik.setObjectName("sekcja")
    guzik.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
    guzik.setCheckable(True)
    guzik.setToolTip(T("Zwija i rozwija tę część ustawień. Widać ją tylko w trybie zaawansowanym."))
    oznacz_krok(guzik, tytul, 0, False)
    guzik.toggled.connect(lambda stan: oznacz_krok(guzik, tytul, 0, stan))
    return guzik


def opisz(panel, opisy):
    """Podpowiedzi dla pól panelu z jednej tabeli {nazwa pola: opis}. Napis w formularzu dostaje opis swojego pola."""
    pola = vars(panel)
    for nazwa, opis in opisy.items():
        pole = pola.get(nazwa)
        if pole is not None and not pole.toolTip():
            pole.setToolTip(opis)
    wiersze = QtWidgets.QFormLayout
    for formularz in panel.findChildren(wiersze):
        for numer in range(formularz.rowCount()):
            napis, pole = formularz.itemAt(numer, wiersze.LabelRole), formularz.itemAt(numer, wiersze.FieldRole)
            if napis and pole and napis.widget() and pole.widget() and not napis.widget().toolTip():
                napis.widget().setToolTip(pole.widget().toolTip())


def para_wyboru(nazwy, rodzic, po_kliknieciu, podpowiedzi=("", "")):
    """Dwa wzajemnie wykluczające się przyciski, jak Zewnętrzny / Wewnętrzny."""
    pasek = QtWidgets.QWidget(rodzic)
    rzad = QtWidgets.QHBoxLayout(pasek)
    rzad.setContentsMargins(0, 0, 0, 0)
    rzad.setSpacing(4)
    przyciski = []
    for nazwa, podpowiedz in zip(nazwy, podpowiedzi):
        przycisk = QtWidgets.QPushButton(T(nazwa))
        przycisk.setObjectName("wybor")
        przycisk.setCheckable(True)
        przycisk.setAutoExclusive(True)
        przycisk.setToolTip(podpowiedz)
        przycisk.clicked.connect(po_kliknieciu)
        przyciski.append(przycisk)
        rzad.addWidget(przycisk)
    return pasek, przyciski


def stopka(glowny_uklad, status, postep, pomocnicze, glowny_przycisk):
    """Dół panelu, taki sam w każdym widoku i dodatku: stan, postęp, główny przycisk na całą szerokość, pod nim rząd spokojnych."""
    rzad = QtWidgets.QHBoxLayout()
    for przycisk in pomocnicze:
        rzad.addWidget(przycisk)
    for widzet in (status, postep, glowny_przycisk):
        glowny_uklad.addWidget(widzet)
    glowny_uklad.addLayout(rzad)


def _rysunek_zarysu(rodzina, rozmiar, bok=112):
    """Zarys gwintu: śruba u dołu, nakrętka u góry. Liczony z tego samego zarysu co bryła, więc nie może się z nią rozejść."""
    from threadstudio_grafika import GRAFIT, MIEDZ, TLO, _linia
    sruba, w = _linia(rodzina, rozmiar, False)
    nakretka, _ = _linia(rodzina, rozmiar, True)
    skok = w.podzialka_mm
    skala, r0 = bok / (2.3 * skok), w.srednica_mm / 2 - .9 * skok

    def wielokat(linia, do_r):
        punkty = linia + [(linia[-1][0], do_r), (linia[0][0], do_r)]
        return QtGui.QPolygonF([QtCore.QPointF(t * skala, bok * .74 - (r - r0) * skala) for t, r in punkty])

    mapa = QtGui.QPixmap(bok, bok)
    mapa.fill(QtGui.QColor(TLO))
    malarz = QtGui.QPainter(mapa)
    malarz.setRenderHint(QtGui.QPainter.Antialiasing)
    malarz.setPen(Qt.NoPen)
    for linia, do_r, barwa in ((nakretka, r0 + 1.6 * skok, GRAFIT), (sruba, r0 - .5 * skok, MIEDZ)):
        malarz.setBrush(QtGui.QColor(barwa))
        malarz.drawPolygon(wielokat(linia, do_r))
    malarz.end()
    return mapa


@lru_cache(maxsize=1)
def _rysunki_rodzin():
    from threadstudio_wymiary import DOMYSLNE_ROZMIARY
    rysunki = {}
    for rodzina, rozmiar in DOMYSLNE_ROZMIARY.items():
        try:
            rysunki[rodzina] = _rysunek_zarysu(rodzina, rozmiar)
        except Exception:
            continue      # rodzina bez policzalnego zarysu zostaje na liście bez rysunku
    return rysunki


def lista_rodzin(nazwy):
    """Lista rodzin gwintów z rysunkiem zarysu przy każdej pozycji."""
    return dodaj_rysunki(lista(nazwy), _rysunki_rodzin(), (56, 56))
