<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik (Threads) 2.1

**Polski** · [English](README.en.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md)

**Gwinty parametryczne w FreeCAD, także do druku 3D.**

Wybierasz gwint z katalogu, a dodatek tworzy go jako nową bryłę albo na wskazanym walcu. Działa bez internetu. Dawniej Thread Studio.

| Wersja | Stan | Wymagania | Licencja |
|:---:|:---:|:---:|:---:|
| 2.1 | rozwojowa | FreeCAD 26.3 | [MIT](LICENSE) |

### [⬇ Pobierz wersję 2.1](https://github.com/SQ2KRR/Gwintownik/raw/main/wydania/Gwintownik-2.1.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="Zarys UNC"><br><sub>Zarys UNC</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/ACME.svg" alt="Zarys ACME"><br><sub>Zarys ACME</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/Rd.svg" alt="Zarys Rd"><br><sub>Zarys Rd</sub></td>
</tr>
</table>

## Możliwości

- 16 rodzin i 516 rozmiarów: M, G, PG, Tr, UNC, UNF, BSW, ACME, Rd i inne
- Gwinty wewnętrzne i zewnętrzne, uproszczone lub fizyczne
- Regulowany luz i warianty otworów do druku FDM
- Gniazda nakrętek i wkładek termicznych
- Ilustrowany katalog zastosowań: 633 pozycje
- Tryb prosty i zaawansowany, opis każdego ustawienia oraz dokumentacja modelu z widokiem, przekrojem i wymiarami, do PDF albo HTML

## Instalacja

**Z menedżera dodatków FreeCAD.** Usuń z katalogu `Mod` kopię zainstalowaną ręcznie. W ustawieniach menedżera, w tabeli **Custom repositories**, dodaj adres `https://github.com/SQ2KRR/Gwintownik` i gałąź `main`. Potem znajdź dodatek na liście i zainstaluj go.

**Ręcznie z paczki:**

1. Usuń z katalogu `Mod` stary folder `ThreadStudio`, jeśli tam jest. Katalog danych pokaże `App.getUserAppDataDir()` w konsoli Pythona FreeCAD.
2. Rozpakuj paczkę do `Mod`. Ma powstać `Mod/Gwintownik/InitGui.py`.
3. Uruchom FreeCAD ponownie i wybierz środowisko **Gwintownik**.

## Pierwsze kroki

1. Otwórz model z bryłą. Panel z zakładką **Gwint wewnętrzny** pojawi się sam.
2. Kliknij miejsce otworu na ścianie albo zaznacz szkic z okręgami.
3. Wybierz rodzinę, rozmiar i model. Do druku 3D służy model **Ze zwojami · luz pod druk FDM**.
4. Naciśnij **Utwórz otwór**. Wydrukuj małą próbkę i skręć ją ze śrubą, zanim wydrukujesz całą część.

## Zanim użyjesz

- To wersja rozwojowa. Żadna rodzina gwintów nie ma potwierdzonego pasowania ani pełnej zgodności z normą.
- Przy zerowym luzie pary G i Tr kolidują ze sobą. Najpierw wydrukuj próbkę.
- Nie używaj do połączeń ciśnieniowych, mających kontakt z żywnością ani odpowiadających za bezpieczeństwo.

## Dokumentacja

- [Instrukcja i ograniczenia](INSTRUKCJA.md)
- [Historia zmian](CHANGELOG.md)
- [Autorzy zdjęć](grafiki/zdjecia/ATRYBUCJA.txt)
- [Szczegółowy opis](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Zgłoś błąd](https://github.com/SQ2KRR/Gwintownik/issues)

## Licencja

Kod i dokumentacja projektu: [MIT](LICENSE). Biblioteki i materiały innych autorów zachowują własne licencje.

---

<p align="center"><a href="https://github.com/SQ2KRR">Wszystkie projekty</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Zasady projektów</a></p>
