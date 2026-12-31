"""Wspólny wygląd paneli STUDIO · Precision 01.

Jeden arkusz i te same fabryki kontrolek dla wszystkich paneli Gwintownik,
żeby gwint na bryle, na powierzchni i otwór gwintowany wyglądały jednakowo.
"""
from threadstudio_jezyk import T

try:
    from PySide import QtWidgets
    from PySide.QtCore import Qt
except ImportError:
    from PySide6 import QtWidgets
    from PySide6.QtCore import Qt

NAZWA_PANELU = "ThreadStudioPanel"


def wlasny(k):
    """Elementy, których nie opisuje wspólny arkusz (threadstudio_wyglad.py)."""
    return f"""
QLabel#naglowek {{ font-weight: 600; }}
QLabel#wymiary {{ border-left: 3px solid {k['akcent']}; padding: 6px 8px; background: {k['zaglebienie']}; border-radius: 4px; }}
QLabel#zrodlo {{ border: 1px dashed {k['akcent']}; padding: 6px 8px; border-radius: 4px; }}
QToolButton#sekcja {{ text-align: left; font-weight: 600; border-color: {k['linia']}; }}
QToolButton#sekcja:checked {{ background: {k['podniesienie']}; }}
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
    guzik = QtWidgets.QToolButton()
    guzik.setObjectName("sekcja")
    guzik.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
    guzik.setCheckable(True)
    guzik.setText("▸  " + tytul)
    guzik.toggled.connect(lambda stan: guzik.setText(("▾  " if stan else "▸  ") + tytul))
    return guzik


def para_wyboru(nazwy, rodzic, po_kliknieciu):
    """Dwa wzajemnie wykluczające się przyciski, jak Zewnętrzny / Wewnętrzny."""
    pasek = QtWidgets.QWidget(rodzic)
    rzad = QtWidgets.QHBoxLayout(pasek)
    rzad.setContentsMargins(0, 0, 0, 0)
    rzad.setSpacing(4)
    przyciski = []
    for nazwa in nazwy:
        przycisk = QtWidgets.QPushButton(T(nazwa))
        przycisk.setObjectName("wybor")
        przycisk.setCheckable(True)
        przycisk.setAutoExclusive(True)
        przycisk.clicked.connect(po_kliknieciu)
        przyciski.append(przycisk)
        rzad.addWidget(przycisk)
    return pasek, przyciski
