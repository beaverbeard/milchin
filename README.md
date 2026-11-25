[Русский](README.md) · [English](README.en.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cover-ru-dark.svg">
  <img src="assets/brand/cover-ru-light.svg" alt="Мильчин — Специально для русского языка." width="1280">
</picture>

# Мильчин

**Специально для русского языка.** Скилл-типограф: приводит текст к нормам русской типографики. Проверяет и исправляет кавычки, тире и пробелы.

[Как установить?](#как-установить) · [Примеры задач](#примеры-задач)

## Как это работает

Вы даёте текст или Markdown-файл. Мильчин проверяет кавычки, тире, пробелы и другие мелочи набора, затем исправляет их по единым правилам с помощью скрипта. Вы получаете аккуратно оформленный текст и можете посмотреть, что изменилось.


## Примеры задач

### Подготовить Markdown к публикации

> Прогони Markdown-файл через Мильчина: приведи в порядок кавычки, тире и пробелы. Покажи команду запуска скрипта и итоговые изменения.

### Проверить набор

> Проверь типографику этого текста скриптом Мильчина. Сначала покажи отчёт и предложенные замены, исходный файл пока не изменяй.

### Завершить вычитку

> Смысл, факты и язык уже проверены. Выполни финальный проход Мильчина по тексту. Покажи изменения и отдельно отметь места с кодом и таблицами для просмотра.


## Как установить?

### Для агентов

Claude Code, Codex / ChatGPT Desktop, Cursor, GitHub Copilot, Gemini CLI — отдайте агенту команду:

```text
Установи скилл «Мильчин»:
https://github.com/beaverbeard/milchin

Используй его, когда мы пишем или редактируем тексты.
```

<details>
<summary>Ещё варианты</summary>

Настройка для каждого агента: [Claude Code](docs/OTHER-APPS.ru.md#claude-code), [ChatGPT Desktop / Codex](docs/OTHER-APPS.ru.md#codex), [Cursor](docs/OTHER-APPS.ru.md#cursor), [GitHub Copilot](docs/OTHER-APPS.ru.md#copilot), [Gemini CLI](docs/OTHER-APPS.ru.md#gemini-cli).

### ChatGPT, Claude или Gemini в браузере

Скачайте [пакет этого скилла](docs/downloads/milchin.zip). Внутри — инструкции, скрипты и ресурсы.

- **ChatGPT:** создайте проект и добавьте инструкции и ресурсы из распакованного пакета. [По шагам](docs/OTHER-APPS.ru.md#chatgpt).
- **Claude:** включите выполнение кода и загрузите ZIP в Customize → Skills. [По шагам](docs/OTHER-APPS.ru.md#claude).
- **Gemini:** откройте Customize → Skills → Create → Upload и загрузите пакет. [По шагам](docs/OTHER-APPS.ru.md#gemini).

Доступные этапы зависят от инструментов приложения. [Как проверить готовность](docs/OTHER-APPS.ru.md#readiness).

### А лучше — вся Редколлегия

Установите [Редколлегию](https://github.com/beaverbeard/redkollegiya) вместе со всеми восемью скиллами: она подключит нужные инструменты для написания, редактуры и вычитки текста. Отдайте агенту команду:

```text
Установи Редколлегию и весь комплект из восьми редакционных скиллов:
https://github.com/beaverbeard/redkollegiya

Используй их, когда мы пишем или редактируем тексты.
```

</details>


## Когда понадобится ваше решение

Просмотрите изменения перед заменой исходного файла, особенно в коде, ссылках и таблицах. Типографский проход не проверяет смысл, факты и грамматику.

## Что внутри

Мильчин выполняет свою часть работы с текстом. Для полного процесса начните с [Редколлегии](https://github.com/beaverbeard/redkollegiya): она подключает нужные инструменты.

<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/brand/system-map-ru-dark-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/system-map-ru-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/brand/system-map-ru-light-narrow.svg">
  <img src="assets/brand/system-map-ru-light.svg" alt="Взаимодействие редакционных скиллов: Мильчин" width="1280">
</picture>

Вся система состоит из восьми скиллов. Ниже — задачи каждого и ссылки на их репозитории.

| Скилл | Чем поможет |
|---|---|
| [Редколлегия / Redkollegiya](https://github.com/beaverbeard/redkollegiya) | Пишет и редактирует тексты. Помогает пройти путь от первого черновика до проверки фактов и финальной вычитки. |
| [Виноградов / Vinogradov](https://github.com/beaverbeard/vinogradov) | Помогает ИИ писать в вашем стиле: изучает ваши тексты и собирает профиль авторского голоса. |
| [Бахтин / Bakhtin](https://github.com/beaverbeard/bakhtin) | Пишет посты, письма и статьи по вашему брифу и материалам, учитывая нужный стиль. |
| [Чуковский / Chukovsky](https://github.com/beaverbeard/chukovsky) | Редактирует тексты. Выстраивает мысль, исправляет провалы в логике и убирает канцелярит. |
| [Аграновский / Agranovsky](https://github.com/beaverbeard/agranovsky) | Скилл-фактчекер для текстов. Проверяет цифры, даты, цитаты и ссылки, показывает источники. |
| [Слопотрон / Slopotron](https://github.com/beaverbeard/slopotron) | Очищает тексты от нейрослопа и AI-клише, которые всех бесят. |
| [Розенталь / Rozental](https://github.com/beaverbeard/rozental) | Скилл-корректор: проверяет и исправляет тексты. Находит ошибки в орфографии, пунктуации и грамматике. |
| [Мильчин / Milchin](https://github.com/beaverbeard/milchin) | Скилл-типограф: приводит текст к нормам русской типографики. Проверяет и исправляет кавычки, тире и пробелы. |

## Рассылка «рИИдактор»

В «рИИдакторе» мы разбираем, как писать и редактировать тексты с ИИ.

Учимся давать понятные задания, сохранять свой голос и замечать то, что нейросеть придумала за вас. Берите приёмы в работу, чтобы тратить меньше времени на переделки и увереннее выпускать тексты.

[Подписаться на рассылку →](https://redaktozavr.ru/rAIdactor?utm_source=skills)


## Почему «Мильчин»

<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/people/biography-ru-dark-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/people/biography-ru-light-mobile.png">
  <source media="(prefers-color-scheme: dark)" srcset="assets/people/biography-ru-dark.png">
  <img src="assets/people/biography-ru-light.png" alt="Аркадий Эммануилович Мильчин (1924–2014). Аркадий Мильчин — редактор и книговед, который учил делать издания удобными для читателя. Вместе с Людмилой Чельцовой он подготовил «Справочник издателя и автора»: подробное руководство по оформлению текста — от сокращений и чисел до заголовков, таблиц и примечаний. Важны не только сами правила, но и объяснение, зачем они нужны и как облегчают чтение. Наш скилл-типограф назван в его честь: на последнем проходе он приводит в порядок кавычки, тире и пробелы, чтобы оформление не мешало содержанию." width="1280">
</picture>

Фото: фотограф не установлен · [источник и условия](assets/people/CREDITS.md).

## Совместимость и исходники

При подключении проверьте доступные инструменты выбранного приложения. Английская страница содержит перевод документации.

[SKILL.md](https://github.com/beaverbeard/milchin/blob/81e378aa75473780eb7696e2fb441e788fe6d2e2/.claude/skills/milchin/SKILL.md) · [MIT](https://github.com/beaverbeard/milchin/blob/81e378aa75473780eb7696e2fb441e788fe6d2e2/LICENSE)
