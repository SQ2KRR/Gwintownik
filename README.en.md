<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik (Threads) 2.1

[Polski](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

**Parametric threads in FreeCAD, including threads for 3D printing.**

Choose a thread from the catalogue and the add-on creates it as a new body or on a selected cylinder. It works offline. Formerly Thread Studio.

| Version | Status | Requires | Licence |
|:---:|:---:|:---:|:---:|
| 2.1 | in development | FreeCAD 26.3 | [MIT](LICENSE) |

### [⬇ Download version 2.1](https://github.com/SQ2KRR/Gwintownik/raw/main/wydania/Gwintownik-2.1.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="UNC profile"><br><sub>UNC profile</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/ACME.svg" alt="ACME profile"><br><sub>ACME profile</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/Rd.svg" alt="Rd profile"><br><sub>Rd profile</sub></td>
</tr>
</table>

## Features

- 16 families and 516 sizes: M, G, PG, Tr, UNC, UNF, BSW, ACME, Rd and others
- Internal and external threads, simplified or physical
- Adjustable clearance and hole variants for FDM printing
- Nut pockets and heat-set insert seats
- Illustrated catalogue of applications with 633 entries
- Simple and advanced mode, a description of every setting, and model documentation with a view, a section and dimensions, saved as PDF or HTML

## Installation

**From the FreeCAD Addon Manager.** Remove any copy you installed by hand from the `Mod` folder. In the manager settings, under **Custom repositories**, add `https://github.com/SQ2KRR/Gwintownik` with the branch `main`. Then find the add-on in the list and install it.

**By hand from the package:**

1. Remove the old `ThreadStudio` folder from `Mod` if it is there. Run `App.getUserAppDataDir()` in the FreeCAD Python console to find the data folder.
2. Extract the package into `Mod`. You should get `Mod/Gwintownik/InitGui.py`.
3. Restart FreeCAD and select the **Gwintownik (Threads)** workbench.

## First steps

1. Open a model with a solid. The panel opens on the **Internal thread** tab.
2. Click the hole position on a face, or select a sketch with circles.
3. Choose the family, size and model. For 3D printing use the **With turns · clearance for FDM printing** model.
4. Press **Create hole**. Print a small sample and try it with a screw before printing the whole part.

## Before you use it

- This is a development version. No thread family has a confirmed fit or full compliance with a standard.
- G and Tr pairs interfere at zero clearance. Print a test sample first.
- Do not use for pressurised, food-contact or safety-critical connections.

## Documentation

- [User guide and limitations (Polish)](INSTRUKCJA.md)
- [Changelog (Polish)](CHANGELOG.md)
- [Photo credits](grafiki/zdjecia/ATRYBUCJA.txt)
- [Detailed description (Polish)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Report a problem](https://github.com/SQ2KRR/Gwintownik/issues)

## Licence

Project code and documentation: [MIT](LICENSE). Third-party libraries and materials keep their own licences.

---

<p align="center"><a href="https://github.com/SQ2KRR">All projects</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Project standard (Polish)</a></p>
