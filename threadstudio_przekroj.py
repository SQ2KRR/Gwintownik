"""Poglądowy przekrój osiowy z profilem aktualnej rodziny."""
from threadstudio_jezyk import T
from threadstudio_wyglad import barwy
try:
    from PySide import QtCore, QtGui, QtWidgets
except ImportError:
    from PySide6 import QtCore, QtGui, QtWidgets
from pathlib import Path
from threadstudio_profile import zarys_narzedzia, kontur as obrys_rowka
from threadstudio_wymiary import wymiary, REPREZENTACJE

# Zdjęcie przykładu dla rodziny; rodziny bez własnego zdjęcia biorą zdjęcie najbliższego zastosowania.
ZDJECIA = {
    "M": ("przyklady/sruba.jpg", T("Śruba metryczna")),
    "PG": ("przyklady/dlawik.jpg", T("Dławik kablowy")),
    "G": ("zdjecia/rury.jpg", T("Złączki rurowe")),
    "Tr": ("zdjecia/tr.jpg", T("Śruba napędowa")),
    "UN": ("zdjecia/jic.jpg", T("Złącze hydrauliczne JIC")),
    "ACME": ("zdjecia/acme.jpg", T("Śruba ACME")),
    "STUB": ("zdjecia/acme.jpg", T("Śruba trapezowa calowa")),
    "S": ("zdjecia/napedy.jpg", T("Napęd śrubowy")),
    "Rd": ("zdjecia/napedy.jpg", T("Gwint okrągły")),
    "Kw": ("zdjecia/napedy.jpg", T("Napęd śrubowy")),
}
ZDJECIE_DOMYSLNE = ("przyklady/sruba.jpg", T("Śruba"))


class Przekroj(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedHeight(130)
        self.setToolTip(T("Przekrój poglądowy. Miedź wskazuje stronę gwintowaną. Wymiary nie są w skali."))
        self.dane = None
        self.plik = None
        self.foto = QtWidgets.QPushButton(self)
        self.foto.setCursor(QtCore.Qt.PointingHandCursor)
        self.foto.setStyleSheet("QPushButton {background: #fff; padding: 0;}")   # zdjęcia mają białe tło w każdym motywie
        self.foto.clicked.connect(self.powieksz)

    def resizeEvent(self, zdarzenie):
        self.foto.setGeometry(151,8,max(1,self.width()-159),90)
        self.foto.setIconSize(self.foto.size()-QtCore.QSize(4,4))

    def zdjecie(self, p):
        nazwa, opis = ZDJECIA.get(p.rodzina, ZDJECIE_DOMYSLNE)
        if p.rozmiar == "M42x1":
            nazwa, opis = "zdjecia/foto_m42.jpg", T("Mocowanie M42")
        if nazwa == self.plik:
            return
        self.plik, self.opis = nazwa, opis
        folder = Path(__file__).parent
        for baza in (folder, folder.parent):
            plik = baza / "grafiki" / nazwa
            if plik.is_file():
                break
        obraz = QtGui.QPixmap(str(plik))
        self.pelny_obraz = obraz
        self.foto.setVisible(not obraz.isNull())
        if nazwa == "przyklady/dlawik.jpg" and not obraz.isNull():
            obraz = obraz.copy(100,65,136,90)
        self.obraz = obraz
        self.foto.setIcon(QtGui.QIcon(obraz))
        self.foto.setToolTip(opis + T(" · przykład zastosowania, rozmiar niepotwierdzony. Kliknij, aby powiększyć."))
        self.foto.setAccessibleName(self.foto.toolTip())

    def powieksz(self):
        okno = QtWidgets.QDialog(self)
        okno.setWindowTitle(self.opis)
        uklad = QtWidgets.QVBoxLayout(okno)
        obraz = QtWidgets.QLabel()
        obraz.setPixmap(self.pelny_obraz.scaled(480,330,QtCore.Qt.KeepAspectRatio,QtCore.Qt.SmoothTransformation))
        uklad.addWidget(obraz)
        uklad.addWidget(QtWidgets.QLabel(T("Przykład zastosowania · rozmiar na zdjęciu niepotwierdzony")))
        okno.exec() if hasattr(okno,"exec") else okno.exec_()

    def ustaw(self, p, powierzchnia=False):
        self.dane = p, powierzchnia
        self.zdjecie(p)
        self.update()

    def paintEvent(self, zdarzenie):
        if not self.dane:
            return
        p, powierzchnia = self.dane
        w = wymiary(p.rodzina, p.rozmiar)
        wew = p.operacja in ("Tuleja", "Otwor slepy")
        pelny = p.operacja == "Walek" and not powierzchnia
        slepy = p.operacja == "Otwor slepy"
        r = w.rdzen_wew_mm if wew else w.rdzen_zew_mm
        d = (w.granica_wew_mm or w.srednica_mm) if wew else w.srednica_mm
        z = zarys_narzedzia(w.podzialka_mm, w.kat_deg, r, d, wew, p.rodzina)
        # Ten sam wielokąt, który tnie bryłę, przycięty do materiału: podgląd nie kłamie.
        rowek = obrys_rowka(z.punkty, r/2, d/2)
        skala = 20 / w.podzialka_mm
        glebokosc = skala*(d-r)/2

        def zaglebienie(promien):
            udzial = (promien - r/2) / ((d - r)/2)
            return udzial if wew else 1 - udzial
        q = QtGui.QPainter(self)
        try:
            q.setRenderHint(QtGui.QPainter.Antialiasing)
            k = barwy()
            kolor = QtGui.QColor
            q.setPen(QtCore.Qt.NoPen)
            q.setBrush(kolor(k['zaglebienie']))
            q.drawRoundedRect(self.rect(), 8, 8)
            q.translate(12, 61)
            q.setClipRect(0,-40,122,80)
            for znak in (1, -1):
                q.save()
                q.scale(1, znak)
                y = 10 if wew else 31
                opoz = 31 if wew else (0 if pelny else 9)
                start = 20 if slepy else 0
                linia = [QtCore.QPointF(start, y)]
                if p.reprezentacja != REPREZENTACJE[0]:
                    for i in range(start+10, 120, 20):
                        for promien, t in rowek:
                            h = zaglebienie(promien)
                            linia.append(QtCore.QPointF(i + t*skala, y + h*glebokosc*(1 if wew else -1)))
                linia.append(QtCore.QPointF(120,y))
                kontur = linia + [QtCore.QPointF(120,opoz), QtCore.QPointF(0,opoz)]
                if slepy:
                    kontur += [QtCore.QPointF(0,0), QtCore.QPointF(start,0)]
                q.setPen(QtCore.Qt.NoPen)
                q.setBrush(kolor(k['skala']))
                q.drawPolygon(QtGui.QPolygonF(kontur))
                q.setPen(QtGui.QPen(kolor(k['akcent']), 1.8))
                q.drawPolyline(QtGui.QPolygonF(linia))
                q.restore()
            q.setPen(QtGui.QPen(kolor(k['tekst_drugi']), 0.8, QtCore.Qt.DashLine))
            q.drawLine(0,0,120,0)
            q.setClipping(False)
            q.translate(0,0)
            font = q.font()
            font.setPixelSize(15)
            font.setBold(True)
            q.setFont(font)
            q.setPen(kolor(k['akcent']))
            q.drawText(0,-39,p.rozmiar.replace("x","×"))
            font.setPixelSize(12)
            font.setBold(False)
            q.setFont(font)
            q.setPen(kolor(k['tekst']))
            q.drawText(0,45,f"P {w.podzialka_mm:.3f} mm · {w.kat_deg:g}°")
            podpis = T("Otwór ślepy") if slepy else T("Otwór przelotowy") if wew and not powierzchnia else T("Wewnętrzny") if wew else T("Zewnętrzny")
            q.drawText(0,61,podpis)
            q.setPen(kolor(k['akcent']))
            q.drawText(139,55,self.opis + "  +")
        finally:
            q.end()
