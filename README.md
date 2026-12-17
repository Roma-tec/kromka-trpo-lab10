# КРОМКА · графический редактор

![Тёмный экран редактора Кромка: плакат СИГНАЛ, инструменты, слои и панель свойств](design/export/screens/S04_Editor_Dark.png)

**ТРПО · лабораторная №10 · S2G11 · вариант 3**  
**Результат:** дизайн настольного редактора афиш и офлайн пакет для сборки кликабельного Figma-прототипа. Это **не работающее приложение**: регистрационные поля, слои, история и экспорт моделируются интерфейсом. Переходы между экранами и темами — цель прототипа.

Кромка рассчитана на небольшую студенческую команду: из готового формата или шаблона можно дойти до выраженного холста, а затем до макета экспорта. Учебная афиша «СИГНАЛ» показывает работу интерфейса без реальных личных данных.

## Открыть за минуту

| Хочу посмотреть | Где |
| --- | --- |
| Полный отчёт | [Векторный PDF](reports/TRPO10-Kromka-Report.pdf) |
| Экраны целиком | [Макеты в PDF](reports/TRPO10-Kromka-Screens.pdf) |
| Схемы отдельно | [Диаграммы в PDF](reports/TRPO10-Kromka-Diagrams.pdf) |
| Подготовить Figma | [Офлайн импорт и пробный прогон](figma/README.md) |
| Восстановить историю и выгрузить | [Windows/PowerShell и GitHub](tools/publish/README.md) |
| Быстро проверить по исходной методичке | [Первичный источник](https://drive.google.com/file/d/1LKaxo8MbDf1yFosvwtrVDc2rDXCJ_UfF/view) · [критерии и ограничения](docs/10-report-and-delivery.md) |

## Девять самостоятельных экранов

У каждого экрана есть светлая и тёмная версии. Для быстрого просмотра открывай PNG, для увеличения и правок — SVG.

| ID | Экран | Светлая тема | Тёмная тема |
| --- | --- | --- | --- |
| S01 | Регистрация | [PNG](design/export/screens/S01_Register_Light.png) · [SVG](design/export/screens/S01_Register_Light.svg) | [PNG](design/export/screens/S01_Register_Dark.png) · [SVG](design/export/screens/S01_Register_Dark.svg) |
| S02 | Главная / проекты | [PNG](design/export/screens/S02_Home_Light.png) · [SVG](design/export/screens/S02_Home_Light.svg) | [PNG](design/export/screens/S02_Home_Dark.png) · [SVG](design/export/screens/S02_Home_Dark.svg) |
| S03 | Новый холст | [PNG](design/export/screens/S03_Create_Light.png) · [SVG](design/export/screens/S03_Create_Light.svg) | [PNG](design/export/screens/S03_Create_Dark.png) · [SVG](design/export/screens/S03_Create_Dark.svg) |
| S04 | Редактор | [PNG](design/export/screens/S04_Editor_Light.png) · [SVG](design/export/screens/S04_Editor_Light.svg) | [PNG](design/export/screens/S04_Editor_Dark.png) · [SVG](design/export/screens/S04_Editor_Dark.svg) |
| S05 | Библиотека ресурсов | [PNG](design/export/screens/S05_Library_Light.png) · [SVG](design/export/screens/S05_Library_Light.svg) | [PNG](design/export/screens/S05_Library_Dark.png) · [SVG](design/export/screens/S05_Library_Dark.svg) |
| S06 | Галерея шаблонов | [PNG](design/export/screens/S06_TemplateGallery_Light.png) · [SVG](design/export/screens/S06_TemplateGallery_Light.svg) | [PNG](design/export/screens/S06_TemplateGallery_Dark.png) · [SVG](design/export/screens/S06_TemplateGallery_Dark.svg) |
| S07 | История | [PNG](design/export/screens/S07_ProjectHistory_Light.png) · [SVG](design/export/screens/S07_ProjectHistory_Light.svg) | [PNG](design/export/screens/S07_ProjectHistory_Dark.png) · [SVG](design/export/screens/S07_ProjectHistory_Dark.svg) |
| S08 | Экспорт | [PNG](design/export/screens/S08_Export_Light.png) · [SVG](design/export/screens/S08_Export_Light.svg) | [PNG](design/export/screens/S08_Export_Dark.png) · [SVG](design/export/screens/S08_Export_Dark.svg) |
| S09 | Настройки | [PNG](design/export/screens/S09_Preferences_Light.png) · [SVG](design/export/screens/S09_Preferences_Light.svg) | [PNG](design/export/screens/S09_Preferences_Dark.png) · [SVG](design/export/screens/S09_Preferences_Dark.svg) |

### Рабочая последовательность

**Демо-вход → Главная → Новый холст → Редактор → Экспорт**  
Дополнительные ветки: библиотека, шаблоны, история и настройки — через одинаковую навигацию. Цвет афиши не меняется вместе с темой оболочки.

| Материалы проектирования | Где |
| --- | --- |
| Черновые и уточнённые схемы | [18 SVG вайрфреймов](design/export/prototypes/) |
| Художественное направление | [Moodboard](design/export/ui-kits/Moodboard.png) |
| UI-kit | [Светлый](design/export/ui-kits/UI_Kit_Light.png) · [Тёмный](design/export/ui-kits/UI_Kit_Dark.png) |
| Структура | [UML Use Case](design/diagrams/UML_Use_Case.svg) · [User Flow Map A4](design/diagrams/User_Flow_Map_A4.svg) |
| Четыре пути | [Первая афиша](design/diagrams/UF01_First_Poster.svg) · [Шаблон](design/diagrams/UF02_Template_Library.svg) · [Экспорт](design/diagrams/UF03_Export.svg) · [История](design/diagrams/UF04_History.svg) |
| Handoff | [Токены](tokens/tokens.json) · [Спрайт](assets/icons/sprite.svg) · [Символы иконочного шрифта](assets/iconfont/README.md) |

## Документация как в образце лабораторной

| Этап | Раздел |
| --- | --- |
| 00 | [Аннотация и оглавление](docs/00-full-report.md) |
| 01 | [Техническое задание](docs/01-tech-spec.md) |
| 02 | [Исследование](docs/02-research.md) |
| 03 | [Сценарии и UML Use Case](docs/03-user-scenarios.md) |
| 04 | [Структура и User Flow](docs/04-ia-userflow.md) |
| 05 | [Прототипирование](docs/05-prototyping.md) |
| 06 | [Стилистика и UI-kit](docs/06-style-moodboard.md) |
| 07 | [Экраны](docs/07-screens.md) |
| 08 | [Анимация](docs/08-motion.md) |
| 09 | [Передача разработчикам](docs/09-handoff.md) |
| 10 | [Отчёт и сдача](docs/10-report-and-delivery.md) |

[Источники и ограничения](SOURCE-NOTES.md) · [Реестр экранов](qa/screens.csv) · [Трассировка](qa/traceability.csv) · [Сценарии проверок](qa/prototype-tests.csv) · [Что проверено](qa/RESULTS.md).

Не публиковать приватный PDF с титулом. Ссылка на Figma появляется после ручного импорта в свой новый файл, здесь не подставлена ссылка на чужой проект или несуществующий результат. Вход в GitHub и публикация выполняются только по собственной команде.
