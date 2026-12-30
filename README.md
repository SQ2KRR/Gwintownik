<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik 0.5.2

**Polski** · [English](README.en.md) · [Русский](README.ru.md)

**Gwinty parametryczne w FreeCAD, także do druku 3D.**

Wybierasz gwint z katalogu, a dodatek tworzy go jako nową bryłę albo na wskazanym walcu. Działa bez internetu. Dawniej Thread Studio.

| Wersja | Stan | Wymagania | Licencja |
|:---:|:---:|:---:|:---:|
| 0.5.2 | rozwojowa | FreeCAD | [MIT](LICENSE) |

### [⬇ Pobierz wersję 0.5.2](https://github.com/SQ2KRR/Gwintownik/archive/refs/heads/main.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="Zarys UNC"><br><sub>Zarys UNC</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/tr.svg" alt="Zarys Tr"><br><sub>Zarys Tr</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/Rd.svg" alt="Zarys Rd"><br><sub>Zarys Rd</sub></td>
</tr>
</table>

## Możliwości

- 16 rodzin i 516 rozmiarów: M, G, PG, Tr, UNC, UNF, BSW, ACME, Rd i inne
- Gwinty wewnętrzne i zewnętrzne, uproszczone lub fizyczne
- Regulowany luz i warianty otworów do druku FDM
- Gniazda nakrętek i wkładek termicznych
- Ilustrowany katalog zastosowań: 633 pozycje

## Instalacja

1. Pobierz ZIP, rozpakuj go i zmień nazwę folderu `Gwintownik-main` na `ThreadStudio`.
2. Skopiuj folder do katalogu `Mod`. Katalog danych pokaże `App.getUserAppDataDir()` w konsoli Pythona FreeCAD.
3. Uruchom FreeCAD ponownie. Na liście środowisk dodatek ma jeszcze starą nazwę **Thread Studio**.

## Zanim użyjesz

- To wersja rozwojowa. Żadna rodzina gwintów nie ma potwierdzonego pasowania ani pełnej zgodności z normą.
- Przy zerowym luzie pary G i Tr kolidują ze sobą. Najpierw wydrukuj próbkę.
- Nie używaj do połączeń ciśnieniowych, mających kontakt z żywnością ani odpowiadających za bezpieczeństwo.

## Dokumentacja

- [Instrukcja i ograniczenia](INSTRUKCJA.md)
- [Autorzy zdjęć](grafiki/zdjecia/ATRYBUCJA.txt)
- [Szczegółowy opis](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Zgłoś błąd](https://github.com/SQ2KRR/Gwintownik/issues)

## Licencja

Kod i dokumentacja projektu: [MIT](LICENSE). Biblioteki i materiały innych autorów zachowują własne licencje.

---

<p align="center"><a href="https://github.com/SQ2KRR">Wszystkie projekty</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Zasady projektów</a></p>
