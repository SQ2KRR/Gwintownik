<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik (Gewinde) 2.0

[Polski](README.md) · [English](README.en.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md)

**Parametrische Gewinde in FreeCAD, auch für den 3D-Druck.**

Wähle ein Gewinde aus dem Katalog, und das Add-on erzeugt es als neuen Körper oder auf einem ausgewählten Zylinder. Es arbeitet offline. Früher hieß es Thread Studio.

| Version | Stand | Voraussetzungen | Lizenz |
|:---:|:---:|:---:|:---:|
| 2.0 | in Entwicklung | FreeCAD 26.3 | [MIT](LICENSE) |

### [⬇ Herunterladen: Version 2.0](https://github.com/SQ2KRR/Gwintownik/raw/main/wydania/Gwintownik-2.0.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="UNC-Profil"><br><sub>UNC-Profil</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/ACME.svg" alt="ACME-Profil"><br><sub>ACME-Profil</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/Rd.svg" alt="Rd-Profil"><br><sub>Rd-Profil</sub></td>
</tr>
</table>

## Funktionen

- 16 Familien und 516 Größen: M, G, PG, Tr, UNC, UNF, BSW, ACME, Rd und andere
- Innen- und Außengewinde, vereinfacht oder ausmodelliert
- Einstellbares Spiel und Lochvarianten für den FDM-Druck
- Taschen für Muttern und Aufnahmen für Einschmelzgewinde
- Bebilderter Anwendungskatalog mit 633 Einträgen
- Einfacher und erweiterter Modus, eine Beschreibung zu jeder Einstellung und Modelldokumentation mit Ansicht, Schnitt und Maßen, gespeichert als PDF oder HTML

## Installation

**Über den Addon-Manager von FreeCAD.** Entferne eine von Hand installierte Kopie aus dem Ordner `Mod`. Trage in den Einstellungen des Managers unter **Custom repositories** die Adresse `https://github.com/SQ2KRR/Gwintownik` und den Branch `main` ein. Suche dann das Add-on in der Liste und installiere es.

**Von Hand aus dem Paket:**

1. Entferne den alten Ordner `ThreadStudio` aus `Mod`, falls er vorhanden ist. Führe `App.getUserAppDataDir()` in der Python-Konsole von FreeCAD aus, um den Datenordner zu finden.
2. Entpacke das Paket nach `Mod`. Es entsteht `Mod/Gwintownik/InitGui.py`.
3. Starte FreeCAD neu und wähle den Arbeitsbereich **Gwintownik (Threads)**.

## Erste Schritte

1. Öffne ein Modell mit einem Körper. Das Panel öffnet sich im Reiter **Internal thread**.
2. Klicke die Lochposition auf einer Fläche an oder wähle eine Skizze mit Kreisen.
3. Wähle Familie, Größe und Modell. Für den 3D-Druck nimmst du **With turns · clearance for FDM printing**.
4. Klicke auf **Create hole**. Drucke ein kleines Probestück und teste es mit einer Schraube, bevor du das ganze Teil druckst.

## Vor der Verwendung

- Dies ist eine Entwicklungsversion. Für keine Gewindefamilie sind Passung oder volle Normkonformität bestätigt.
- Paarungen G und Tr überschneiden sich bei Spiel null. Drucke zuerst ein Probestück.
- Nicht für Verbindungen unter Druck, mit Lebensmittelkontakt oder mit Sicherheitsfunktion verwenden.
- Die Oberfläche dieser Version gibt es auf Englisch, Polnisch und Russisch. Eine deutsche Oberfläche ist geplant; bis dahin stehen hier die englischen Bezeichnungen der Schaltflächen.

## Dokumentation

- [Handbuch und Einschränkungen (Polnisch)](INSTRUKCJA.md)
- [Änderungsverlauf (Polnisch)](CHANGELOG.md)
- [Bildnachweise](grafiki/zdjecia/ATRYBUCJA.txt)
- [Ausführliche Beschreibung (Polnisch)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Fehler melden](https://github.com/SQ2KRR/Gwintownik/issues)

## Lizenz

Code und Dokumentation des Projekts: [MIT](LICENSE). Bibliotheken und Materialien anderer Urheber behalten ihre eigenen Lizenzen.

---

<p align="center"><a href="https://github.com/SQ2KRR">Alle Projekte</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Projektstandard (Polnisch)</a></p>
