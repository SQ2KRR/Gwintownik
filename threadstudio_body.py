"""Spójność historii Part Design. Geometria cech pozostaje lokalna."""
from threadstudio_jezyk import T
import FreeCAD as App


def sprawdz_body(obj, koniec=None):
    body = obj.getParentGeoFeatureGroup()
    if body is None or body.TypeId != "PartDesign::Body" or obj not in body.Group:
        raise ValueError(T("Body · cecha gwintu nie należy do bryły Part Design."))
    if body.Tip not in body.Group or (koniec is not None and body.Tip != koniec):
        raise ValueError(T("Body · nieprawidłowa ostatnia cecha. Sprawdź Tip w drzewie."))
    return body


def aktywuj(Gui, obj):
    body = sprawdz_body(obj)
    if obj.Document != App.ActiveDocument:
        raise ValueError(T("Wróć do dokumentu z gwintem."))
    widok = Gui.getDocument(obj.Document.Name).activeView()
    widok.setActiveObject("pdbody", body)
    if widok.getActiveObject("pdbody") != body:
        raise RuntimeError(T("Kliknij dwukrotnie {0} w drzewie Part Design.").format(body.Label))
    return body


def zakoncz(Gui, obj, nowy):
    ostrzezenia = []
    try:
        aktywuj(Gui, obj)
    except Exception as blad:
        ostrzezenia.append(T("Aktywacja Body · {0}").format(blad))
    if nowy and obj.Document == App.ActiveDocument:
        try:
            Gui.Selection.clearSelection()
        except Exception as blad:
            ostrzezenia.append(T("Zaznaczenie · {0}").format(blad))
        try:
            widok = Gui.getDocument(obj.Document.Name).activeView()
            widok.viewAxonometric()
            widok.fitAll()
            Gui.updateGui()
        except Exception as blad:
            ostrzezenia.append(T("Widok · {0}. Użyj Dopasuj widok.").format(blad))
    return ostrzezenia
