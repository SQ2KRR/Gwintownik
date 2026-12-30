<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/Gwintownik.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="Gwintownik"></p>

# Gwintownik 0.7

[Polski](README.md) · [English](README.en.md) · **Русский**

**Параметрические резьбы в FreeCAD, в том числе для 3D-печати.**

Выберите резьбу из каталога, и дополнение создаст её как новое тело или на указанном цилиндре. Работает без интернета. Прежнее название — Thread Studio.

| Версия | Состояние | Требования | Лицензия |
|:---:|:---:|:---:|:---:|
| 0.7 | в разработке | FreeCAD 26.3 | [MIT](LICENSE) |

### [⬇ Скачать версию 0.7](https://github.com/SQ2KRR/Gwintownik/raw/main/wydania/Gwintownik-0.7.zip)

<table>
<tr>
<td width="33%" align="center"><img src="grafiki/profile/auto/UNC.svg" alt="Профиль UNC"><br><sub>Профиль UNC</sub></td>
<td width="33%" align="center"><img src="grafiki/profile/auto/ACME.svg" alt="Профиль ACME"><br><sub>Профиль ACME</sub></td>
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

**Через менеджер дополнений FreeCAD.** Удалите из папки `Mod` копию, установленную вручную. В настройках менеджера, в таблице **Custom repositories**, добавьте адрес `https://github.com/SQ2KRR/Gwintownik` и ветку `main`. Затем найдите дополнение в списке и установите его.

**Вручную из пакета:**

1. Удалите из каталога `Mod` старую папку `ThreadStudio`, если она есть. Каталог данных покажет `App.getUserAppDataDir()` в консоли Python FreeCAD.
2. Распакуйте архив в `Mod`. Должен появиться `Mod/Gwintownik/InitGui.py`.
3. Перезапустите FreeCAD и выберите верстак **Gwintownik**.

## Первые шаги

1. Откройте модель с телом. Панель откроется на вкладке **Gwint wewnętrzny** (внутренняя резьба).
2. Щёлкните место отверстия на грани или выберите эскиз с окружностями.
3. Выберите семейство, размер и модель. Для 3D-печати используйте модель **Ze zwojami FDM** (резьба для FDM).
4. Нажмите **Utwórz otwór** (создать отверстие). Напечатайте небольшой образец и проверьте его винтом, прежде чем печатать всю деталь.

## Перед использованием

- Это версия в разработке. Ни у одного семейства резьб не подтверждены посадка и полное соответствие стандарту.
- При нулевом зазоре пары G и Tr пересекаются. Сначала напечатайте образец.
- Не используйте для соединений под давлением, контактирующих с пищей или отвечающих за безопасность.

## Документация

- [Инструкция и ограничения (на польском)](INSTRUKCJA.md)
- [История изменений (на польском)](CHANGELOG.md)
- [Авторы фотографий](grafiki/zdjecia/ATRYBUCJA.txt)
- [Подробное описание (на польском)](dokumentacja/OPIS_SZCZEGOLOWY.md)
- [Сообщить об ошибке](https://github.com/SQ2KRR/Gwintownik/issues)

## Лицензия

Код и документация проекта: [MIT](LICENSE). Библиотеки и материалы других авторов сохраняют свои лицензии.

---

<p align="center"><a href="https://github.com/SQ2KRR">Все проекты</a> · <a href="https://github.com/SQ2KRR/SQ2KRR/blob/main/KONSTYTUCJA.md">Правила проектов (на польском)</a></p>
