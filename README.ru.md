<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik 0.5.2

[Polski](README.md) · [English](README.en.md) · **Русский**

**Параметрические резьбы в FreeCAD, в том числе для 3D-печати.**

Выберите резьбу из каталога, и дополнение создаст её как новое тело или на указанном цилиндре. Работает без интернета. Прежнее название — Thread Studio.

| Версия | Состояние | Требования | Лицензия |
|:---:|:---:|:---:|:---:|
| 0.5.2 | в разработке | FreeCAD | [MIT](LICENSE) |

### [⬇ Скачать версию 0.5.2](https://github.com/SQ2KRR/Gwintownik/archive/refs/heads/main.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="Профиль UNC"><br><sub>Профиль UNC</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/tr.svg" alt="Профиль Tr"><br><sub>Профиль Tr</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/Rd.svg" alt="Профиль Rd"><br><sub>Профиль Rd</sub></td>
</tr>
</table>

## Возможности

- 16 семейств и 516 размеров: M, G, PG, Tr, UNC, UNF, BSW, ACME, Rd и другие
- Внутренние и наружные резьбы, упрощённые или физические
- Регулируемый зазор и варианты отверстий для FDM-печати
- Гнёзда под гайки и термовставки
- Иллюстрированный каталог применений: 633 позиции

## Установка

1. Скачайте и распакуйте ZIP, затем переименуйте папку `Gwintownik-main` в `ThreadStudio`.
2. Скопируйте папку в каталог `Mod`. Каталог данных покажет `App.getUserAppDataDir()` в консоли Python FreeCAD.
3. Перезапустите FreeCAD. В списке верстаков пока осталось старое имя **Thread Studio**.

## Перед использованием

- Это версия в разработке. Ни у одного семейства резьб не подтверждены посадка и полное соответствие стандарту.
- При нулевом зазоре пары G и Tr пересекаются. Сначала напечатайте образец.
- Не используйте для соединений под давлением, контактирующих с пищей или отвечающих за безопасность.

## Документация

- [Инструкция и ограничения (на польском)](INSTRUKCJA.md)
- [Авторы фотографий](grafiki/zdjecia/ATRYBUCJA.txt)
- [Подробное описание (на польском)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Сообщить об ошибке](https://github.com/SQ2KRR/Gwintownik/issues)

## Лицензия

Код и документация проекта: [MIT](LICENSE). Библиотеки и материалы других авторов сохраняют свои лицензии.

---

<p align="center"><a href="https://github.com/SQ2KRR">Все проекты</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Правила проектов (на польском)</a></p>
