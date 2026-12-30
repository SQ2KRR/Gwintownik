<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik 0.5.2

[Polski](README.md) · **English** · [Русский](README.ru.md)

**Parametric threads in FreeCAD, including threads for 3D printing.**

Choose a thread from the catalogue and the add-on creates it as a new body or on a selected cylinder. It works offline. Formerly Thread Studio.

| Version | Status | Requires | Licence |
|:---:|:---:|:---:|:---:|
| 0.5.2 | in development | FreeCAD | [MIT](LICENSE) |

### [⬇ Download version 0.5.2](https://github.com/SQ2KRR/Gwintownik/archive/refs/heads/main.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="UNC profile"><br><sub>UNC profile</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/tr.svg" alt="Tr profile"><br><sub>Tr profile</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/Rd.svg" alt="Rd profile"><br><sub>Rd profile</sub></td>
</tr>
</table>

## Features

- 16 families and 516 sizes: M, G, PG, Tr, UNC, UNF, BSW, ACME, Rd and others
- Internal and external threads, simplified or physical
- Adjustable clearance and hole variants for FDM printing
- Nut pockets and heat-set insert seats
- Illustrated catalogue of applications with 633 entries

## Installation

1. Download and extract the ZIP, then rename the `Gwintownik-main` folder to `ThreadStudio`.
2. Copy the folder into `Mod`. Run `App.getUserAppDataDir()` in the FreeCAD Python console to find the data folder.
3. Restart FreeCAD. The workbench list still shows the old name, **Thread Studio**.

## Before you use it

- This is a development version. No thread family has a confirmed fit or full compliance with a standard.
- G and Tr pairs interfere at zero clearance. Print a test sample first.
- Do not use for pressurised, food-contact or safety-critical connections.

## Documentation

- [User guide and limitations (Polish)](INSTRUKCJA.md)
- [Photo credits](grafiki/zdjecia/ATRYBUCJA.txt)
- [Detailed description (Polish)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Report a problem](https://github.com/SQ2KRR/Gwintownik/issues)

## Licence

Project code and documentation: [MIT](LICENSE). Third-party libraries and materials keep their own licences.

---

<p align="center"><a href="https://github.com/SQ2KRR">All projects</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Project standard (Polish)</a></p>
