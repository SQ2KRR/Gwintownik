# Historia zmian

## 2.1 — 02.01.2027

Numer 2.1, bo dochodzą dwa języki. Gwinty są takie same jak w 2.0.

- **Niemiecki i francuski** w całym dodatku: panel, podpowiedzi, katalog, komunikaty i dokumentacja modelu. Razem jest pięć języków, a wybiera się je przyciskiem z flagą.
- W nazwie dodatku jest dopisek po niemiecku i francusku: **Gwintownik (Gewinde)** i **Gwintownik (Filetages)**.
- Tłumaczeń nie sprawdzał jeszcze nikt, dla kogo to język ojczysty. Poprawki są mile widziane w zgłoszeniach.

## 2.0 — 1.01.2027

Numer 2.0, bo zmienia się obsługa panelu i dochodzi dokumentacja modelu. Gwinty są takie same jak w 1.2.

- **Panel jak w pozostałych dodatkach.** Pod nagłówkiem jest przełącznik **Prosty | Zaawansowany**. Prosty pokazuje ponumerowane kroki i najważniejsze wymiary, zaawansowany wszystko. Żadna opcja nie zniknęła, a wartości ustawione w trybie zaawansowanym zostają.
- **Wybór z rysunkami.** Krok 1 to trzy obrazki: otwór gwintowany, gwint zewnętrzny, tuleja lub nakrętka. Lista rodzin pokazuje zarys każdego gwintu.
- **Co robi to ustawienie?** Pasek nad przyciskami opisuje pole, na którym stoi mysz albo kursor. Działa także przy wyłączonych dymkach i daje się zwinąć.
- **Każde pole i przycisk ma opis.** Pilnuje tego test.
- **Dokumentacja…** Nowy przycisk opisuje gotowy gwint albo otwór: widok modelu, lista części, wnętrze w przekroju, wymiary i uwagi przed drukiem. Zapiszesz ją w PDF albo w jednym pliku HTML.
- **Główny przycisk** stoi pierwszy i ma całą szerokość panelu, pomocnicze są pod nim.
- **Poprawka:** po angielsku i rosyjsku nie dało się nagwintować istniejącego walca, bo właściwość dostawała przetłumaczoną nazwę.
- Sprawdzono w FreeCAD 26.3 pod Linuksem, w oknie na wirtualnym ekranie. Nie sprawdzono w Windows, we Flatpaku ani w starszych wersjach FreeCAD. Niczego nie wydrukowano.

## 1.2 — 31.12.2026

- Po angielsku i rosyjsku obok polskiej nazwy jest dopisek, co dodatek robi: **Gwintownik (Threads)**. Widać go na liście środowisk, w menu i na stronie projektu. Po polsku nazwa jest bez zmian.
- Gwinty są takie same jak w 1.1.

## 1.1 — 31.12.2026

- Modele gwintów są takie same jak w 1.0.
- **Panel zawsze otwiera się na pełną wysokość okna po prawej**, na zakładce obok „Zadań”. Wcześniej pusty panel „Zadania” zabierał miejsce i dodatek kulił się w dolnym rogu.
- Wygląd jest wspólny dla wszystkich dodatków SQ2KRR: ten sam nagłówek z przyciskami „?”, „◐” (wygląd), flagą i „☰”, te same kolory pól, list i przycisków.
- Przycisk „◐” daje cztery ustawienia: Auto (jak FreeCAD), Jasny, Ciemny i Wysoki kontrast. Wybór działa od razu we wszystkich dodatkach. Auto rozpoznaje teraz ciemny motyw FreeCAD, więc znikły białe pola na ciemnym tle.
- Szerokość panelu jest zapamiętywana i wspólna. Panel odpięty lub przeniesiony zostaje tam, gdzie go położysz.

## 1.0 — 31.12.2026

- **Przycisk języka z flagą w nagłówku panelu.** Do wyboru: Auto (jak FreeCAD), polski, angielski i rosyjski. Wygląda tak samo we wszystkich dodatkach SQ2KRR.
- Wybór języka jest wspólny: zmiana w jednym dodatku działa w pozostałych. Program proponuje ponowne uruchomienie FreeCAD, żeby cały interfejs zmienił się naraz.
- Numer 1.0 wynika z zasady numeracji: po 0.9 jest 1.0. Modele gwintów są takie same jak w 0.9.

## 0.9 — 30.12.2026

- Napis „Brak normy” przy gwincie prostokątnym jest przetłumaczony na angielski i rosyjski.

## 0.8 — 30.12.2026

- Interfejs po angielsku i rosyjsku. Dodatek bierze język z FreeCAD, a w menu **Gwintownik → Język / Language** możesz wybrać inny.
- Długie nazwy rodzin gwintów nie rozpychają już panelu.
- Projekty zapisane wcześniej otwierają się bez zmian w każdym języku.

## 0.7 — 30.12.2026

- Dodatek można zainstalować i aktualizować z menedżera dodatków FreeCAD. Adres repozytorium podajesz raz w ustawieniach menedżera.

## 0.6 — 30.12.2026

- Dodatek nazywa się teraz **Gwintownik** (dawniej Thread Studio).
- Numer wersji ma postać X.Y.
- Poprawka: otwory gwintowane ze szkicu znowu się tworzą.
- Poprawka: otwory przelotowe i szyki działają w FreeCAD 26.3. Program przerywał pracę po pierwszej nieudanej próbie nacięcia zwojów.
- Doszedł plik `package.xml` dla menedżera dodatków FreeCAD.
- Nazwy modułów, poleceń i ustawienia użytkownika zostają bez zmian, więc wcześniejsze projekty się otwierają. Edycja starszego gwintu zmienia też nazwę jego bryły na nową.

Wcześniejsze zmiany opisuje [INSTRUKCJA.md](INSTRUKCJA.md).
