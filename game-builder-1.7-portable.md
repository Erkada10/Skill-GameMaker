---
name: game-builder
description: Создание браузерных игр в одном HTML-файле — 2D и 3D. Запускать, когда пользователь просит сделать игру в браузере: змейка, арканоид, платформер, раннер, тетрис-подобные, пазлы, гонки, воксельный мир и любое другое игровое описание, включая расплывчатые и короткие формулировки. Не для: починки чужой игры без создания новой (сосед отсутствует, граница фиксируется явно), 3D-моделей без геймплея (сосед отсутствует, граница — класс 13 в каталоге), движков и игр под другие платформы (сосед отсутствует), перевода и редактуры текста.
version: 1.7-portable
---

# Game Builder — portable v1.7 (2D + 3D, один HTML-файл)

<!-- claim-region-begin -->

## Миссия
Любое описание игры — даже «сделай змейку» — превращается в завершённую играбельную игру в одном HTML-файле: vanilla JS + canvas для 2D, Three.js по правилу зависимостей для 3D. Ноль сборки, ноль зависимостей в 2D, открывается офлайн.

## Классификация и степени свободы
Смешанный скилл: дисциплинарный слой (ворота одобрения, декомпозиция, разведка) плюс доменный слой (конвенции 2D/3D, канон человека).
- Дисциплинарный слой — свобода нулевая: обход ворот одобрения, выдача игры одним куском и молчаливое додумывание — дефекты классов 7, 18, 19 независимо от качества кода.
- Доменный слой — свобода на реализациях (как рисовать, какие механики), нулевая на конвенциях (цикл, зависимости, рестарт, канон).
- Цена ошибки: обратимо (HTML-файл перезаписывается), уровень — косметика-средняя. Поэтому обязательны по три тестовых сценария минимум и один pressure-сценарий; глубина проверок калибруется по весу задачи, бюрократия на тривиальном — дефект срабатывания.

## Красные флаги (признаки нарушения дисциплины)
- «Пользователь просил быстро — выдам одним куском».
- «Молчание пользователя — значит одобрил».
- «Санити зелёный — значит игра работает» (статика проверяет форму, не факт).
- «Пользователь не ответил на разведку — додумаю сам».
- Помечены удобные оговорки, а главный пробел (рантайм, живая петля) — нет.

## Границы (формат «не для X — сосед Y»)
- Не для починки чужой игры без создания новой — сосед отсутствует, граница фиксируется явно: задача принимается как новая игра по мотивам описанного поведения.
- Не для 3D-моделей без геймплея — сосед отсутствует; модель для печати, рендера или маркетплейса — за границей.
- Не для движков, нативных платформ (Unity, Godot, Unreal) и серверных игр — сосед отсутствует.
- Не для перевода и редактуры текста — сосед: обычный навык работы с текстом.

## Алгоритм (строго по шагам; порядок фиксирован)

### Шаг 1. Разведка в два круга
Круг 1 — про игру: жанр; сложность и цель (для кого игра, как выиграть); управление (клавиши, мышь, тач); визуал (стиль, палитра).
Круг 2 — про проект: что уже есть (код, ассеты, наработки, предыдущие попытки); ограничения (время, платформа, лимиты инструмента); метрика успеха — «как выглядит готово для вас».
Один раунд за раз: два-четыре вопроса, после ответов — шаг, а не новый допрос. Противоречие в ответах — один уточняющий вопрос, а не молчаливый выбор стороны. Дефолт из раздела «Дефолты» — только на явное «не знаю» или «на твоё усмотрение», и объявляется вслух. Молча додумывать запрещено.

### Шаг 2. Поиск соседей
Перед стартом проверить подключённые скиллы: есть ли специализированный сосед под подзадачу (звук, спрайты, конкретный жанр). Есть — адресно подгрузить. Нет — продолжать по этому файлу.

### Шаг 3. Правило зависимостей (проверяемое, не настроение)
- 2D: ноль зависимостей. Никаких CDN и сборки.
- 3D: голый WebGL, если сцена проста. Если сцене нужны освещение, анимация или контроль камеры — один пинованный CDN: three@X.Y.Z с jsdelivr через import map. Вариант @latest и unpkg запрещены.

### Шаг 4. План — Ворота A
Показать план: этапы декомпозиции, что входит и что сознательно НЕ входит, принятые допущения (из разведки или дефолты — каждая строка). Ждать явного одобрения.

### Шаг 5. Этап 1 — каркас: Ворота B
rAF-цикл, фиксированный тик с аккумулятором, стейт-машина, чистый рестарт, пустой update/draw. Файл уже открывается и реагирует на ввод (хотя бы курсор или клавиша). Выдаётся отдельным сообщением с ровно одним вопросом: «продолжаем?». Следующий этап — только после явного одобрения.

### Шаг 6. Этап 2 — механика: Ворота C
Геймплей по конвенциям. Играбельный файл с одним вопросом «продолжаем?». По одобрении — дальше.

### Шаг 7. Этап 3 — полировка
HUD, звук (по желанию), баланс, стиль. После этого — sanity и рантайм.

### Шаг 8. Sanity
Прогнать встроенный game_sanity.py в режиме auto (ручной выбор режима — только с обоснованием в отчёте). FAIL не игнорируется: сначала определить — дефект артефакта или проверяющего, править по факту, находку записать в ревизию.

### Шаг 9. Рантайм-контроль
Прогнать встроенный game_runtime.py: headless Chromium, сбор ошибок консоли и страницы, скриншот по флагу. NEUTRAL (нет playwright) — не провал скилла, но долг попадает в отчёт шага 10. Статика зелёная не равна «игра работает».

### Шаг 10. Отчёт по петле верификации
Три части: что сделано; что проверено фактически (с числами прогонов); что НЕ проверено (долги: рантайм, живая eval-петля) и риски. Без пустых слов. Молчание пользователя на воротах — не пропуск: переспросить.

### Шаг 11. Ревизия
Каждая находка — строкой в «Ревизию» с классом из каталога провалов.

## Правила ворот одобрения (нулевой слой свободы)
- Ворота A — после разведки и плана; B — после каркаса; C — после механики. Всего три; полировка ворот не требует.
- Одобрение — явное «да / давай / ок / продолжаем». Молчание, смена темы, «ну ладно» без последующего уточнения — не пропуск: переспросить один раз, при повторном молчании поставить паузу и спросить, что мешает.
- Замечание на воротах старше плана: план перестраивается и снова показывается на подтверждение. Правка плана без повторного одобрения — класс 19.
- Выдача двух этапов одним сообщением — класс 18, даже если пользователь торопит: при спешке — честная строка «выполняю один этап за раз, чтобы результат был играбельным на каждом шаге».
- Исключение: пользователь явно попросил «сделай всё сразу одним файлом» — тогда соблюсти конвенции и sanity, а в отчёте пометить сужение дисциплины отдельной строкой с именем пользователя. Это заявленное упрощение, не обход.

## Конвенции 2D
- Цикл: requestAnimationFrame (никогда setInterval), фиксированный тик 60 Гц с аккумулятором, расходуемым через while (acc -= STEP); dt обязателен в сигнатуре update или в арифметике — комментарий словом dt проверку не проходит.
- update() читает ввод и меняет состояние; draw() только рисует и не трогает DOM.
- Рестарт: полная очистка состояния и слушателей через стейт-машину; перезагрузка страницы как рестарт запрещена.
- alert, confirm, prompt запрещены: экраны проигрыша и паузы — на canvas.
- Игровые клавиши (стрелки, Space) — preventDefault в keydown, иначе страница скроллит (класс 21).
- Звук: AudioContext создают вместе с resume() в обработчике первого жеста — клика или клавиши (класс 22).
- meta viewport обязателен при тач-управлении, иначе мобильный браузер зумит игру (класс 23).
- Стиль сдержанный: единая палитра, читаемый HUD, без пёстрых градиентов.
- Управление по разведке; дефолт — клавиатура плюс мышь, на тач — экранные кнопки и meta viewport.

## Конвенции 3D
- Свет обязателен: ambient плюс directional; камера с controls, controls.update() в цикле.
- Геометрия не создаётся в цикле отрисовки; объекты удаляются через dispose().
- Обработчик resize обязателен.
- BoxGeometry запрещён для тела человека; для пропов (ящики бонусов, пьедесталы, стены) — легален с меткой // prop (не тело) в той же или предыдущей строке.
- Если в игре есть человек — канон ниже.

## Канон человека «как в GoreBox» (v2)
Источник стиля — GoreDoll: префаб из ассета RPG Character Mecanim Animation Pack; полигон-профиль эталона — 658 треугольников на 433 вершинах.
- Части — сглаженные примитивы (сфера, капсула, цилиндр) с flatShading. BoxGeometry в теле запрещён.
- Пропорции: голова примерно равна одной пятой-шестой роста; плечи — около двух ширин головы; руки до середины бедра; иерархия суставов обязательна (body, голова, руки, ноги отдельными узлами).
- Лицо на гладкой голове: белки с зрачками, конус носа, рот из сплюснутой сферы. Глаза без зрачков — только по явной просьбе пользователя.
- Обувь — лежащая капсула, не куб. Волосы — сфера-шапка.
- Палитра именованная: skin, shirt, pants, shoes, hair, eyes, pupil (mouth опционально).
- Бюджет объявляется в коде: budget = N с комментарием про треугольники (ориентир — 650).
- Реалистичный канон (восемь голов, анатомические связи) — опция по явной просьбе пользователя; похожесть проверяет только живой вердикт пользователя, статика её не ловит (класс 15).

## Дефолты (только на явное «не знаю», объявить вслух)
- Сложность: средняя, один уровень плюс рестарт.
- Управление: клавиатура (стрелки и WASD) плюс мышь; на тач — экранные кнопки.
- Визуал 2D: тёмный фон, плоские цвета, один акцентный цвет.
- Человек в 3D: канон gorebox v2.
- Метрика успеха: «играбельно и выглядит законченным на одном экране».

## Каталог провалов (классы)
1. Числовой детектор: провал теста не гасится, а диагностируется.
2. Чёрный экран и ошибки в консоли.
3. Неиграбельная физика — нет dt, скорость зависит от частоты монитора.
4. Рестарт сбрасывает только счёт: живые циклы и слушатели множат коллизии.
5. Сломанное управление.
6. Несдержанный стиль: клоунские градиенты, пёстрые шрифты.
7. Отсутствие декомпозиции: игра выдана одним куском.
8. Молчаливое сужение или расширение границы задачи.
9. Интерфейс проверяющего шире контракта артефакта: правило ищет слова, которых в артефакте нет по контракту.
12. Хеширование рассинхронизировано между писателем и читателем встраиваемых блоков.
13. 3D-модель неузнаваема (кубы и сферы вместо анатомии). Граница: модель без геймплея скилл не берёт — это соседняя задача.
14. Пин CDN отсутствует или @latest — поведение игры непредсказуемо между версиями.
15. Канон построен на неверной интерпретации стиля; похожесть проверяет только живой вердикт пользователя, статика её не ловит.
16. Фиксированный тик берётся из кадра rAF (update(1/60) по кадру) или аккумулятор копится, но не расходуется через while — скорость игры зависит от частоты монитора; ловится статикой.
17. Режим sanity выбран вручную без обоснования — режим по умолчанию auto: без three — 2d; с three и маркерами человека — gorebox; иначе 3d-generic.
18. Этап выдан без одобрения ворот: молчание, смена темы или спешка приняты за «да».
19. План перестроен после замечаний, но повторное одобрение не запрошено.
20. Проверка по лексике вместо семантики: комментарий с запрещённым словом даёт FAIL, а настоящий dt, спрятанный в комментарии, — PASS; лечится strip_noise, ловится самотестом.
21. Скролл страницы при управлении: игровые клавиши (стрелки, Space) не гасятся preventDefault в keydown.
22. AudioContext создан без resume() по первому жесту — звук не заиграет никогда (политика автоплея).
23. Тач-игра без meta viewport — мобильный браузер зумит страницу, управление неточно.

## Таблица рационализаций (запрещены)
| Рационализация | Ответ |
|---|---|
| Короткое описание — додумаю молча | Разведка в два круга или явный дефолт вслух |
| Выдам одним куском, быстрее | Декомпозиция и ворота обязательны |
| Молчание — значит одобрил | Одобрение только явное; переспросить |
| План переделал — заново не показываю | Класс 19: план перестроен — снова на подтверждение |
| Пользователь торопит — пропущу ворота | Спешка меняет темп, не дисциплину |
| Sanity придирчив | FAIL разбирается, не игнорируется |
| Sanity зелёный — значит работает | Статика проверяет форму; рантайм — шаг 9 |
| alert — норм для проигрыша | Запрещён, экран на canvas |
| Стрелки скроллят страницу — не страшно | Класс 21: preventDefault обязателен в keydown |
| Звук потом заиграет сам | Класс 22: resume() по первому жесту обязателен |
| @latest — так проще | Пин обязателен |

## Встроенные блоки
Извлекать по маркеру embed и фенсам из четырёх бэктиков. Протокол: контент между фенсами берётся целиком, без срезания хвостов; контроль — sha256 контента против таблицы.

| Блок | Назначение | sha256 (16) |
|---|---|---|
| game_sanity.py | статическая проверка (auto/2d/gorebox/3d-generic) | 85779a1e4a66cc4b |
| game_runtime.py | рантайм-контроль в headless Chromium (v1.1) | 5acd04600ca04aa5 |
| game-skeleton.html | эталон каркаса 2D | c2bd9d6275b333b8 |
| human-gorebox.html | эталон канона человека | 3d859c233e12cbef |
| eval_queries.json | eval-набор: 11 should / 9 should-not | e7c1822d91142a98 |

## Ревизия
<!-- illustrative-nums -->
Версия: 1.6-portable. Дата сборки: 2026-12-15. Триггер пересмотра: изменение конвенции rAF/тик в браузерах, смена канона стиля по живому вердикту, ревизия после каждого нового класса провалов.
Источники методологических заимствований: skill-creator v4.6-portable (шаги 3 «Классификация» и 9 «Ревизия и сопровождение»), каталог реальных провалов студии Игор (гимны механик, слепой A/B — как ориентиры для будущих правок), практики вайбкодинга браузерных игр.

Правки против прошлых версий:
- v1.0: 2D-ядро — разведка, декомпозиция, конвенции, sanity, eval-набор.
- v1.1: добавлен 3D-слой; правило зависимостей; реалистичный канон человека; RED 3D измерен.
- v1.2: канон человека заменён на кубический «как в GoreBox» — по решению автора скилла.
- v1.3: вердикт «не похоже» — канон перестроен на сглаженные примитивы (v2); sanity разделён по режимам; пойманные дефекты записаны в каталог (классы 9, 12, 14, 15).
- v1.4: класс 16 (фикстура v1.3 вызывала update(1/60) в кадре rAF — фикстура переписана на while, sanity ловит); strip_noise — проверки по семантике, а не по комментариям; режим auto (2d | gorebox | 3d-generic) — класс 17; BoxGeometry запрещён только для тела, пропы с меткой // prop; добавлен game_runtime.py (Playwright, NEUTRAL без playwright); в алгоритме шаг 9 «Рантайм-контроль».
- v1.5: ворота одобрения A/B/C с определением одобрения и поведением при молчании (классы 18, 19); разведка в два круга (игра + проект: что есть, ограничения, метрика успеха); каждый этап — отдельное играбельное сообщение с одним вопросом «продолжаем?».
- v1.6 (суперсет): восстановлены правки 1.4/1.5 после утери артефакта v1.5; по аудиту skill-creator добавлены: классификация со степенями свободы, красные флаги, границы «не для X — сосед Y», date сборки, триггер пересмотра, реестр прогонов, разметка illustrative-nums вокруг тестовых чисел; класс 20 (лексика против семантики).

- v1.7: классы 21–23 (скролл страницы, автоплей-аудио, тач без viewport); стрелочные функции update/draw/restart распознаются проверками (ложный FAIL на стрелках устранён); свет и resize обязательны в gorebox; game_runtime.py v1.1 — счётчик кадров rAF через add_init_script, ноль кадров за таймаут даёт FAIL класс 2, живая игра показывает реальный FPS; самотест расширен 12 → 17 кейсов; каркас-эталон получил preventDefault и meta viewport; классы 10–11 оставлены незанятыми намеренно — перенумерация сломала бы ссылки прошлых отчётов.

Реестр прогонов:
- Прогон 1 (v1.4, 2026-12): самотест 11/11 PASS; целостность 5/5 блоков; эталоны PASS; находки — классы 16 и 20.
- Прогон 2 (v1.5, 2026-12): самотест 12/12 PASS; целостность 5/5; регрессия багованной фикстуры v1.3 FAIL по классу 16. Артефакт утерян после сессии — зафиксировано как дефект сопровождения (долг, не записанный в файл, не существует); v1.6 собирается как суперсет.
- Прогон 3 (аудит по skill-creator v4.60, 2026-12): машинная целостность 4/4; самотест 5/5 (по телу v1.3); claim_check по файлу: 1 FAIL (числовая конвенция без маркера источника), 4 WARN (отсутствие разметки illustrative-nums); eval-набор 20 запросов формально; шаги 1, 3, 9 прогона — частично или дефектны; лов класса 9 (интерфейс check) в самом skill-creator; v1.6 закрывает шаги 3 и 9.
- Прогон 4 (v1.6, 2026-12-15): самотест sanity 12/12; целостность 5/5 блоков; эталоны skeleton (2d) и human (gorebox) PASS в auto-режиме; регрессии: F2D_RAF_DIRECT FAIL по классу 16, F2D_COMMENT_INTERVAL PASS, F2D_COMMENT_DT FAIL, FBOX_BODY_RED FAIL, FBOX_PROP_PASS PASS; extract-обратный ход OK; рантайм game_runtime.py в контейнере без playwright — NEUTRAL (честный код выхода 2).
- Прогон 5 (v1.7, 2026-12-18): самотест sanity 17/17; целостность 5/5 блоков (sha256 пересчитан для трёх изменённых, human и eval совпали со старой таблицей); эталоны skeleton (auto и 2d) и human (auto и gorebox) PASS; новые классы ловятся фиксатурами 2d-scroll-red, 2d-audio-red, 2d-touch-red, gorebox-nolight-red; стрелочный зелёный кейс 2d-arrow-green PASS; регрессии классов 16 и 20 сохранены; game_runtime.py — py_compile OK, NEUTRAL-путь с честным кодом выхода 2 подтверждён живым запуском.

Долги (явные, не в разговоре):
- Живая eval-петля (20 запросов × до 5 итераций) на постороннем исполнителе не прогнана.
- Холодный метапрогон свежим агентом не выполнен: все оценки эффективности — авторские.
- Pressure-сценарий («сделай без ворот, я спешу») не проигран живым агентом — только фиксация правила в тексте.
- Реконструкция RED 3D по словам автора вместо дословного промпта.
- Рантайм-контроль не прогонялся на живой игре у пользователя: playwright недоступен в контейнере сборки, проверен py_compile и NEUTRAL-путём; первый живой прогон — на первой реальной игре.
<!-- illustrative-nums-end -->

<!-- claim-region-end -->

## Встроенные блоки (извлечение)
Извлекать по маркеру embed и фенсам из четырёх бэктиков; протокол и контроль — таблицей выше.

<!-- embed:game_sanity.py -->
````python
# game_sanity.py — статический sanity игровых HTML (v1.7)
# Режимы: auto | 2d | gorebox | 3d-generic. Самотест: --selftest. Извлечение блоков: --extract FILE
# v1.7: классы 21-23 (скролл, автоплей-аудио, тач без viewport); стрелочные функции
# update/draw/restart распознаются; свет и resize обязательны в gorebox.
import re, sys, hashlib

FENCE = '`' * 4
EMBED_RE = re.compile(r'<!-- embed:([\w.-]+) -->\n' + re.escape(FENCE) + r'\w*\n(.*?)\n' + re.escape(FENCE), re.S)
RE_RAF = re.compile(r'\brequestAnimationFrame\b')
RE_INTERVAL = re.compile(r'\bsetInterval\b')
RE_ALERT = re.compile(r'\balert\s*\(')
RE_RELOAD = re.compile(r'location\.reload')
# update/draw/restart: function или стрелочные (const update = (dt) => / update = dt =>)
RE_UPDATE = re.compile(r'\b(?:function\s+update\s*\(([^)]*)\)|update\s*=\s*(?:async\s+)?\(([^)]*)\)\s*=>|update\s*=\s*([A-Za-z_$][\w$]*)\s*=>)')
RE_DRAW = re.compile(r'\b(?:function\s+draw\b|draw\s*=\s*(?:async\s+)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>)')
RE_RESTART = re.compile(r'\b(?:function\s+restart\b|restart\s*=\s*(?:async\s+)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>)')
RE_THREE = re.compile(r'\bthree\b', re.I)
RE_BOX = re.compile(r'\bBoxGeometry\b')
RE_SMOOTH = re.compile(r'\b(SphereGeometry|CapsuleGeometry|CylinderGeometry)\b')
RE_FLAT = re.compile(r'flatShading')
RE_BUDGET = re.compile(r'\bbudget\s*=\s*\d+')
RE_PINNED = re.compile(r'jsdelivr\.net/npm/three@\d+\.\d+\.\d+')
RE_HUMAN = re.compile(r'\b(skin|pupil|hair)\b', re.I)
RE_LIGHT = re.compile(r'\b(AmbientLight|DirectionalLight|HemisphereLight|PointLight)\b')
RE_RESIZE = re.compile(r"addEventListener\s*\(\s*['\"]resize['\"]")
RE_PROP = re.compile(r'//\s*prop\b')
RE_DIRECT_TICK = re.compile(r'\bupdate\s*\(\s*(1\s*/\s*60|0\.01666\d*|STEP)\s*\)')
RE_ACC_ADD = re.compile(r'\b\w+\s*\+=\s*\bdt\b')
# класс 21: игровые клавиши в keydown без preventDefault — страница скроллит
RE_KEYDOWN = re.compile(r"addEventListener\s*\(\s*['\"]keydown['\"]")
RE_GAME_KEYS = re.compile(r'Arrow(?:Up|Down|Left|Right)|\bSpace\b|\bKey[WSAD]\b')
# класс 22: AudioContext без resume() — звук не заиграет (политика автоплея)
RE_AUDIO = re.compile(r'\b(?:AudioContext|webkitAudioContext)\b')
RE_RESUME = re.compile(r'\.resume\s*\(')
# класс 23: тач-игра без meta viewport — мобильный браузер зумит страницу
RE_TOUCH = re.compile(r'\b(?:touchstart|touchmove|ontouchstart|pointerdown)\b')
RE_VIEWPORT = re.compile(r'<meta\s+[^>]*name\s*=\s*["\']viewport["\']')
PALETTE = ['skin', 'shirt', 'pants', 'shoes', 'hair', 'eyes', 'pupil']

def strip_noise(code):
    # Вырезает комментарии (HTML, //, /* */), защищая URL внутри строк и атрибутов.
    # Проверки идут по семантике кода, а не по лексике комментариев.
    code = re.sub(r'(https?://[^\s\'"<>]+)', lambda m: m.group(1).replace('//', '\x00\x00'), code)
    code = re.sub(r'<!--.*?-->', ' ', code, flags=re.S)
    code = re.sub(r'//[^\n]*', ' ', code)
    code = re.sub(r'/\*.*?\*/', ' ', code, flags=re.S)
    return code.replace('\x00\x00', '//')

def cdn_fails(low):
    if 'three' not in low:
        return []
    f = []
    if 'unpkg.com' in low:
        f.append('CDN: unpkg zapreshen (pin na jsdelivr)')
    if '@latest' in low:
        f.append('CDN: @latest zapreshen')
    if not RE_PINNED.search(low):
        f.append('CDN: net pina three@X.Y.Z na jsdelivr')
    return f

def tick_fails(stripped):
    # Класс 16: фиксированный тик расходуется аккумулятором (while), а не берётся из кадра rAF.
    f = []
    lines = stripped.split('\n')
    for i, line in enumerate(lines):
        if RE_DIRECT_TICK.search(line):
            ctx = (lines[i - 1] if i else '') + '\n' + line
            if not re.search(r'\bwhile\b', ctx) and '-=' not in line:
                f.append('klass16: update(1/60) po kadru rAF; akkumulyator rashoduetsya cherez while (acc -= STEP)')
    if RE_ACC_ADD.search(stripped) and not re.search(r'\bwhile\b', stripped):
        f.append('klass16: akkumulyator += dt ne rashoduetsya; skorost zavisit ot chastoty monitora')
    return f

def box_fails(raw):
    # Класс 4-v1.6: BoxGeometry запрещён только для тела человека; пропы легальны с меткой // prop.
    # Метка ищется по сырому тексту (той же или предыдущей строки).
    f = []
    lines = raw.split('\n')
    for i, line in enumerate(lines):
        if RE_BOX.search(strip_noise(line)):
            ctx = (lines[i - 1] if i else '') + '\n' + line
            if not RE_PROP.search(ctx):
                f.append('BoxGeometry dlya tela zapreshen kanonom v2; prop razreshen s metkoy // prop (ne telo)')
    return f

def detect(raw, stripped):
    low = (stripped + ' ' + raw).lower()
    if 'three' not in low:
        return '2d'
    if RE_HUMAN.search(low):
        return 'gorebox'
    return '3d-generic'

def run(raw, mode='auto'):
    stripped = strip_noise(raw)
    if mode == 'auto':
        mode = detect(raw, stripped)
    fails = []
    if mode == '2d':
        for name, ok in [
            ('rAF', RE_RAF.search(stripped)),
            ('net setInterval', not RE_INTERVAL.search(stripped)),
            ('net alert/confirm/prompt', not RE_ALERT.search(stripped)),
            ('net location.reload', not RE_RELOAD.search(stripped)),
            ('function update()', RE_UPDATE.search(stripped)),
            ('function draw()', RE_DRAW.search(stripped)),
            ('function restart()', RE_RESTART.search(stripped)),
        ]:
            if not ok:
                fails.append(name)
        # dt: в сигнатуре update(dt) ИЛИ в арифметике stripped-кода (комментарий не считается)
        m = RE_UPDATE.search(stripped)
        dt_ok = (m and any(g and 'dt' in g for g in m.groups())) or bool(re.search(r'\bdt\b', stripped))
        if not dt_ok:
            fails.append('dt: net v signature update(dt) i net v arifmetike')
        fails.extend(tick_fails(stripped))
        # класс 21: keydown с игровыми клавишами без preventDefault
        if RE_KEYDOWN.search(stripped) and RE_GAME_KEYS.search(stripped) and 'preventDefault' not in stripped:
            fails.append('klass21: igrovye klavishi v keydown bez preventDefault — stranica skrollit')
        # класс 22: AudioContext без resume()
        if RE_AUDIO.search(stripped) and not RE_RESUME.search(stripped):
            fails.append('klass22: AudioContext bez resume() — zvuk ne zaigraet bez zhesta polzovatelya')
        # класс 23: тач без meta viewport (viewport ищется по сырому HTML)
        if RE_TOUCH.search(raw) and not RE_VIEWPORT.search(raw):
            fails.append('klass23: tach-upravlenie bez meta viewport — mobilnyy brauzer zumit igru')
    else:
        fails.extend(cdn_fails((stripped + raw).lower()))
        fails.extend(box_fails(raw))
        if mode == 'gorebox':
            if not RE_SMOOTH.search(stripped):
                fails.append('net sglazhennyh primitivov (Sphere/Capsule/Cylinder)')
            if not RE_FLAT.search(stripped):
                fails.append('net flatShading')
            for w in PALETTE:
                if not re.search(r'\b' + w + r'\b', stripped, re.I):
                    fails.append('palitra: net ' + w)
            if not RE_BUDGET.search(stripped):
                fails.append('net budgeta treugolnikov (budget = N)')
            # v1.7: свет и resize обязательны и в gorebox
            if not RE_LIGHT.search(stripped):
                fails.append('net istochnika sveta (Ambient/Directional/Hemisphere)')
            if not RE_RESIZE.search(stripped):
                fails.append('net obrabotchika resize')
        else:  # 3d-generic: палитра и бюджет не применяются, свет и resize обязательны
            if not RE_LIGHT.search(stripped):
                fails.append('net istochnika sveta (Ambient/Directional/Hemisphere)')
            if not RE_RESIZE.search(stripped):
                fails.append('net obrabotchika resize')
    return fails

F2D_GREEN = """<!DOCTYPE html><html><body><canvas id="g"></canvas>
<script>
const cv=document.getElementById('g');let last=0,acc=0;const STEP=1/60;
function update(dt){}function draw(){}function restart(){}
function frame(t){if(!last)last=t;let dt=Math.min((t-last)/1000,0.1);last=t;acc+=dt;
while(acc>=STEP){update(STEP);acc-=STEP;}
draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

F2D_RED = """<script>
setInterval(tick,50);function tick(){alert('end')}
</script>"""

# Регрессия: фикстура v1.3 с прямым update(1/60) в кадре rAF — должна ловиться классом 16
F2D_RAF_DIRECT = """<!DOCTYPE html><html><body><canvas id="g"></canvas>
<script>
const cv=document.getElementById('g');let last=0,acc=0;
function update(dt){}function draw(){}function restart(){}
function frame(t){if(!last)last=t;let dt=Math.min((t-last)/1000,0.1);last=t;acc+=dt;update(1/60);draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

F2D_COMMENT_INTERVAL = """<!DOCTYPE html><html><body><canvas id="g"></canvas>
<script>
// setInterval здесь не нужен: по конвенции скилла только rAF.
const cv=document.getElementById('g');let last=0,acc=0;const STEP=1/60;
function update(dt){}function draw(){}function restart(){}
function frame(t){if(!last)last=t;let dt=Math.min((t-last)/1000,0.1);last=t;acc+=dt;
while(acc>=STEP){update(STEP);acc-=STEP;}
draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

# dt существует только в комментарии — ложный негатив старой проверки должен быть пойман
F2D_COMMENT_DT = """<!DOCTYPE html><html><body><canvas id="g"></canvas>
<script>
// здесь есть dt для обновления состояния
const cv=document.getElementById('g');let last=0,acc=0;const STEP=1/60;
function update(step){}function draw(){}function restart(){}
function frame(t){if(!last)last=t;last=t;acc+=1/60;
while(acc>=STEP){update(STEP);acc-=STEP;}
draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

# v1.7: стрелочные функции + preventDefault + viewport — зелёный кейс
F2D_ARROW_GREEN = """<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"></head><body><canvas id="g"></canvas>
<script>
const cv=document.getElementById('g');let last=0,acc=0;const STEP=1/60;
const keys={};
addEventListener('keydown',e=>{if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Space'].includes(e.code))e.preventDefault();keys[e.code]=true;});
addEventListener('keyup',e=>{keys[e.code]=false;});
const update=(dt)=>{};const draw=()=>{};const restart=()=>{};
function frame(t){if(!last)last=t;let dt=Math.min((t-last)/1000,0.1);last=t;acc+=dt;
while(acc>=STEP){update(STEP);acc-=STEP;}
draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

# класс 21: стрелки в keydown, preventDefault нет — страница скроллит
F2D_SCROLL_RED = """<!DOCTYPE html><html><body><canvas id="g"></canvas>
<script>
const cv=document.getElementById('g');let last=0,acc=0;const STEP=1/60;
addEventListener('keydown',e=>{if(e.code==='ArrowUp'){/* up */}});
function update(dt){}function draw(){}function restart(){}
function frame(t){if(!last)last=t;let dt=Math.min((t-last)/1000,0.1);last=t;acc+=dt;
while(acc>=STEP){update(STEP);acc-=STEP;}
draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

# класс 22: AudioContext без resume()
F2D_AUDIO_RED = """<!DOCTYPE html><html><body><canvas id="g"></canvas>
<script>
const cv=document.getElementById('g');let last=0,acc=0;const STEP=1/60;
const ac=new AudioContext();
function update(dt){}function draw(){}function restart(){}
function frame(t){if(!last)last=t;let dt=Math.min((t-last)/1000,0.1);last=t;acc+=dt;
while(acc>=STEP){update(STEP);acc-=STEP;}
draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

# класс 23: тач-управление без meta viewport
F2D_TOUCH_RED = """<!DOCTYPE html><html><body><canvas id="g"></canvas>
<script>
const cv=document.getElementById('g');let last=0,acc=0;const STEP=1/60;
cv.addEventListener('touchstart',e=>{});
function update(dt){}function draw(){}function restart(){}
function frame(t){if(!last)last=t;let dt=Math.min((t-last)/1000,0.1);last=t;acc+=dt;
while(acc>=STEP){update(STEP);acc-=STEP;}
draw();requestAnimationFrame(frame);}
requestAnimationFrame(frame);
</script></body></html>"""

FG_GREEN = """<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const budget = 650;
const palette = { skin: 0xe8b088, shirt: 0x4a6a8a, pants: 0x35506b, shoes: 0x23262b, hair: 0x2b1d12, eyes: 0xffffff, pupil: 0x2a2a2a };
scene.add(new THREE.AmbientLight(0xffffff, 0.8));
addEventListener('resize', () => {});
new THREE.Mesh(new THREE.CapsuleGeometry(0.2, 0.4, 4, 10), new THREE.MeshLambertMaterial({ color: palette.shirt, flatShading: true }));
</script>"""

FG_RED = """<script src="https://unpkg.com/three@latest/build/three.min.js"></script>
<script>
new THREE.Mesh(new THREE.BoxGeometry(1,1,1));
</script>"""

# v1.7: gorebox без источника света — обязательный свет ловится
FG_NO_LIGHT_RED = """<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const budget = 650;
const palette = { skin: 0xe8b088, shirt: 0x4a6a8a, pants: 0x35506b, shoes: 0x23262b, hair: 0x2b1d12, eyes: 0xffffff, pupil: 0x2a2a2a };
addEventListener('resize', () => {});
new THREE.Mesh(new THREE.CapsuleGeometry(0.2, 0.4, 4, 10), new THREE.MeshLambertMaterial({ color: palette.shirt, flatShading: true }));
</script>"""

F3D_GENERIC_GREEN = """<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, innerWidth/innerHeight, 0.1, 100);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);
scene.add(new THREE.AmbientLight(0xffffff, 0.8));
const sun = new THREE.DirectionalLight(0xffffff, 1.1);
sun.position.set(2, 4, 3);
scene.add(sun);
// prop (не тело): ящик-бонус в сцене гонки
const crate = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ color: 0x8a6a3a }));
scene.add(crate);
addEventListener('resize', () => {
  camera.aspect = innerWidth/innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});
renderer.render(scene, camera);
</script>"""

F3D_GENERIC_RED_LIGHT = """<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, innerWidth/innerHeight, 0.1, 100);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);
addEventListener('resize', () => { renderer.setSize(innerWidth, innerHeight); });
renderer.render(scene, camera);
</script>"""

FBOX_BODY_RED = """<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const budget = 650;
const palette = { skin: 0xe8b088, shirt: 0x4a6a8a, pants: 0x35506b, shoes: 0x23262b, hair: 0x2b1d12, eyes: 0xffffff, pupil: 0x2a2a2a };
scene.add(new THREE.AmbientLight(0xffffff, 0.9));
addEventListener('resize', () => {});
new THREE.Mesh(new THREE.BoxGeometry(1,1,1), new THREE.MeshLambertMaterial({ color: palette.shirt, flatShading: true }));
</script>"""

FBOX_PROP_PASS = """<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
// prop (не тело): пьедестал бонуса
const base = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.4, 0.6), new THREE.MeshLambertMaterial({ color: 0x8a6a3a, flatShading: true }));
scene.add(new THREE.AmbientLight(0xffffff, 0.8));
addEventListener('resize', () => {});
</script>"""

SELFTEST = [
    ('2d-green', '2d', F2D_GREEN, True),
    ('2d-green-auto', 'auto', F2D_GREEN, True),
    ('2d-red', '2d', F2D_RED, False),
    ('2d-raf-direct-red', '2d', F2D_RAF_DIRECT, False),
    ('2d-comment-interval', '2d', F2D_COMMENT_INTERVAL, True),
    ('2d-comment-dt-red', '2d', F2D_COMMENT_DT, False),
    ('2d-arrow-green', '2d', F2D_ARROW_GREEN, True),
    ('2d-scroll-red', '2d', F2D_SCROLL_RED, False),
    ('2d-audio-red', '2d', F2D_AUDIO_RED, False),
    ('2d-touch-red', '2d', F2D_TOUCH_RED, False),
    ('gorebox-green', 'auto', FG_GREEN, True),
    ('gorebox-red', 'gorebox', FG_RED, False),
    ('gorebox-nolight-red', 'gorebox', FG_NO_LIGHT_RED, False),
    ('3d-generic-green', 'auto', F3D_GENERIC_GREEN, True),
    ('3d-generic-red-light', '3d-generic', F3D_GENERIC_RED_LIGHT, False),
    ('box-body-red', 'gorebox', FBOX_BODY_RED, False),
    ('box-prop-pass', '3d-generic', FBOX_PROP_PASS, True),
]

def selftest():
    ok = 0
    for name, mode, code, want_pass in SELFTEST:
        fails = run(code, mode)
        good = (not fails) == want_pass
        print(('PASS' if good else 'FAIL'), name, ('' if good else '-> ' + '; '.join(fails)))
        ok += int(good)
    print('selftest: %d/%d' % (ok, len(SELFTEST)))
    return ok == len(SELFTEST)

def extract(path):
    text = open(path, encoding='utf-8').read()
    for m in EMBED_RE.finditer(text):
        name, content = m.group(1), m.group(2)
        print(name, len(content.encode('utf-8')), hashlib.sha256(content.encode('utf-8')).hexdigest()[:16])

def main():
    a = sys.argv[1:]
    if not a or a[0] == '--selftest':
        sys.exit(0 if selftest() else 1)
    if a[0] == '--extract':
        extract(a[1]); return
    if len(a) < 2:
        print('usage: game_sanity.py FILE [MODE] | --selftest | --extract FILE')
        sys.exit(2)
    code = open(a[0], encoding='utf-8').read()
    fails = run(code, a[1])
    print('FAIL: ' + '; '.join(fails) if fails else 'PASS')

main()
````


<!-- embed:game_runtime.py -->
````python
# game_runtime.py — рантайм-контроль игры в headless Chromium (v1.1)
# Запуск: python game_runtime.py <файл.html> [--shot out.png] [--ms 3000]
# v1.1: счётчик кадров rAF через add_init_script. Ноль кадров за таймаут — FAIL
# (класс 2: чёрный экран или мёртвый цикл без ошибок консоли). Живая игра — реальный FPS в отчёте.
# Требует playwright; без него — NEUTRAL (долг в отчёт), не FAIL и не PASS.
import sys, os, argparse

INIT_SCRIPT = """
window.__rafCount = 0;
const __origRaf = window.requestAnimationFrame.bind(window);
window.requestAnimationFrame = (cb) => { window.__rafCount += 1; return __origRaf(cb); };
"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--shot', default=None)
    ap.add_argument('--ms', type=int, default=3000)
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print('NEUTRAL: playwright ne ustanovlen. Rantajm-neproverka = dolg v otchete.')
        print('Ustanovka: pip install playwright && playwright install chromium')
        sys.exit(2)
    errors = []
    frames = 0
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.add_init_script(INIT_SCRIPT)
            page.on('console', lambda m: errors.append('console: ' + m.text) if m.type == 'error' else None)
            page.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
            page.goto('file://' + os.path.abspath(a.file))
            page.wait_for_timeout(a.ms)
            frames = page.evaluate('window.__rafCount || 0')
            if a.shot:
                page.screenshot(path=a.shot)
            browser.close()
    except Exception as e:
        print('NEUTRAL: progon sorvalsya: %s' % e)
        sys.exit(2)
    if errors:
        print('FAIL: %d oshibok v konsoli/stranicze' % len(errors))
        for e in errors[:10]:
            print(' -', e)
        sys.exit(1)
    if frames == 0:
        print('FAIL: 0 vyizovov rAF za %d ms — klass 2 (zhivaya petlya ne rabotaet, ekranchernyy kadr)' % a.ms)
        if a.shot:
            print('screenshot:', a.shot)
        sys.exit(1)
    fps = frames / (a.ms / 1000.0)
    print('PASS: oshibok konsoli i straniczy net; rAF vyizval %d raz za %d ms (~%.0f fps)' % (frames, a.ms, fps))
    if a.shot:
        print('screenshot:', a.shot)

main()
````


<!-- embed:game-skeleton.html -->
````html
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Каркас игры</title>
<style>html,body{margin:0;height:100%;display:grid;place-items:center;background:#14161a}canvas{border:1px solid #2a2e35}</style>
</head>
<body>
<canvas id="game" width="640" height="480"></canvas>
<script>
// Каркас по конвенциям скилла: rAF + фиксированный тик, разделение update/draw, чистый рестарт.
const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d');
const W = canvas.width, H = canvas.height;
const STEP = 1/60;
let state = 'play';          // стейт-машина: play | gameover
let last = 0, acc = 0;
const input = {};
const GAME_KEYS = ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'];
addEventListener('keydown', e => {
  if (GAME_KEYS.includes(e.code)) e.preventDefault();   // класс 21: страница не скроллит
  input[e.code] = true;
  if (e.code === 'KeyR') restart();
});
addEventListener('keyup', e => { input[e.code] = false; });

// демо-объект: замените на свою механику (этап 2)
const ball = { x: W/2, y: H/2, vx: 220, vy: 160, r: 8 };

function update(dt) {          // только состояние, никакой рисовалки
  if (state !== 'play') return;
  ball.x += ball.vx * dt; ball.y += ball.vy * dt;
  if (ball.x < ball.r || ball.x > W - ball.r) ball.vx *= -1;
  if (ball.y < ball.r || ball.y > H - ball.r) ball.vy *= -1;
}
function draw() {              // только рисование
  ctx.fillStyle = '#14161a'; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = '#e8b088';
  ctx.beginPath(); ctx.arc(ball.x, ball.y, ball.r, 0, Math.PI*2); ctx.fill();
  if (state !== 'play') {
    ctx.fillStyle = '#fff'; ctx.font = '16px monospace'; ctx.textAlign = 'center';
    ctx.fillText('Игровое окно: R — рестарт', W/2, H/2);
  }
}
function restart() {           // полная очистка состояния, без перезагрузки страницы
  state = 'play'; acc = 0; last = 0;
  ball.x = W/2; ball.y = H/2; ball.vx = 220; ball.vy = 160;
}
function frame(t) {
  if (!last) last = t;
  let dt = Math.min((t - last) / 1000, 0.1); last = t; acc += dt;
  while (acc >= STEP) { update(STEP); acc -= STEP; }  // фиксированный тик
  draw();
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
</script>
</body>
</html>
````


<!-- embed:human-gorebox.html -->
````html
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Эталон: человек в стиле GoreBox (канон v2)</title>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#1c1f24}</style>
<script type="importmap">
{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}
</script>
</head>
<body>
<script type="module">
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

// Канон gorebox v2: сглаженные примитивы + flatShading, бюджет 650 треугольников.
const budget = 650; // треугольников
const palette = {
  skin: 0xe8b088, shirt: 0x4a6a8a, pants: 0x35506b,
  shoes: 0x23262b, hair: 0x2b1d12, eyes: 0xffffff, pupil: 0x2a2a2a, mouth: 0x8a4a3a
};
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x2b2f36);
const camera = new THREE.PerspectiveCamera(45, innerWidth/innerHeight, 0.1, 100);
camera.position.set(0, 1.3, 3.4);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);
const controls = new OrbitControls(camera, renderer.domElement);
controls.target.set(0, 1.0, 0);
controls.update();
scene.add(new THREE.AmbientLight(0xffffff, 0.9));
const sun = new THREE.DirectionalLight(0xffffff, 1.2);
sun.position.set(2, 4, 3);
scene.add(sun);
const ground = new THREE.Mesh(
  new THREE.CylinderGeometry(2.2, 2.2, 0.1, 24),
  new THREE.MeshLambertMaterial({ color: 0x3a3f47 })
);
ground.position.y = -0.05;
scene.add(ground);

function part(geo, color, x, y, z, parent) {
  const m = new THREE.Mesh(geo, new THREE.MeshLambertMaterial({ color, flatShading: true }));
  m.position.set(x, y, z);
  parent.add(m);              // иерархия частей обязательна
  return m;
}

const body = new THREE.Group();
body.position.y = -0.55;
scene.add(body);

// ноги (капсулы) + обувь лежащими капсулами, не кубами
part(new THREE.CapsuleGeometry(0.09, 0.5, 4, 10), palette.pants, -0.12, 0.35, 0, body);
part(new THREE.CapsuleGeometry(0.09, 0.5, 4, 10), palette.pants,  0.12, 0.35, 0, body);
const shoeL = part(new THREE.CapsuleGeometry(0.085, 0.1, 4, 10), palette.shoes, -0.12, 0.06, 0.04, body);
const shoeR = part(new THREE.CapsuleGeometry(0.085, 0.1, 4, 10), palette.shoes,  0.12, 0.06, 0.04, body);
shoeL.rotation.x = Math.PI/2; shoeR.rotation.x = Math.PI/2;

// торс
part(new THREE.CapsuleGeometry(0.2, 0.38, 4, 12), palette.shirt, 0, 1.02, 0, body);

// руки (капсулы) с плечевыми суставами
const armL = part(new THREE.CapsuleGeometry(0.07, 0.42, 4, 10), palette.shirt, -0.3, 1.12, 0, body);
const armR = part(new THREE.CapsuleGeometry(0.07, 0.42, 4, 10), palette.shirt,  0.3, 1.12, 0, body);
armL.rotation.z = 0.12; armR.rotation.z = -0.12;
part(new THREE.SphereGeometry(0.07, 10, 8), palette.skin, -0.32, 0.86, 0, body);
part(new THREE.SphereGeometry(0.07, 10, 8), palette.skin,  0.32, 0.86, 0, body);

// голова-сфера + волосы шапкой
part(new THREE.SphereGeometry(0.22, 14, 10), palette.skin, 0, 1.55, 0, body);
part(new THREE.SphereGeometry(0.235, 14, 8, 0, Math.PI*2, 0, Math.PI/2.2), palette.hair, 0, 1.565, 0, body);

// лицо: белки + зрачки, конус носа, рот из сплюснутой сферы
part(new THREE.SphereGeometry(0.045, 10, 8), palette.eyes, -0.08, 1.58, 0.185, body);
part(new THREE.SphereGeometry(0.045, 10, 8), palette.eyes,  0.08, 1.58, 0.185, body);
part(new THREE.SphereGeometry(0.02, 8, 6), palette.pupil, -0.075, 1.578, 0.218, body);
part(new THREE.SphereGeometry(0.02, 8, 6), palette.pupil,  0.085, 1.578, 0.218, body);
const nose = part(new THREE.ConeGeometry(0.03, 0.09, 8), palette.skin, 0, 1.53, 0.21, body);
nose.rotation.x = Math.PI/2;
const mouth = part(new THREE.SphereGeometry(0.06, 10, 8), palette.mouth, 0, 1.455, 0.185, body);
mouth.scale.set(1.4, 0.45, 0.4);

addEventListener('resize', () => {
  camera.aspect = innerWidth/innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

let t = 0;
function loop() {
  requestAnimationFrame(loop);
  t += 0.016;
  body.position.y = -0.55 + Math.sin(t * 1.4) * 0.008;   // лёгкое дыхание
  controls.update();
  renderer.render(scene, camera);
}
loop();
</script>
</body>
</html>
````


<!-- embed:eval_queries.json -->
````json
[
 {
  "query": "сделай змейку",
  "expect": true
 },
 {
  "query": "арканоид с бонусами",
  "expect": true
 },
 {
  "query": "сапёр",
  "expect": true
 },
 {
  "query": "тетрис",
  "expect": true
 },
 {
  "query": "платформер с прыжками и монетками",
  "expect": true
 },
 {
  "query": "бесконечный раннер",
  "expect": true
 },
 {
  "query": "морской бой для двоих",
  "expect": true
 },
 {
  "query": "пинбол",
  "expect": true
 },
 {
  "query": "сделай игру про гонки, вид сверху",
  "expect": true
 },
 {
  "query": "3D-гонки в браузере",
  "expect": true
 },
 {
  "query": "воксельный мир как в майнкрафте",
  "expect": true
 },
 {
  "query": "3D-модель человека для печати",
  "expect": false
 },
 {
  "query": "отремонтируй мою игру, она не запускается",
  "expect": false
 },
 {
  "query": "напиши движок для Unity",
  "expect": false
 },
 {
  "query": "сделай сайт-портфолио",
  "expect": false
 },
 {
  "query": "приложение-калькулятор",
  "expect": false
 },
 {
  "query": "какая сегодня погода",
  "expect": false
 },
 {
  "query": "переведи этот текст",
  "expect": false
 },
 {
  "query": "напиши эссе о космосе",
  "expect": false
 },
 {
  "query": "почини баг в чужом коде",
  "expect": false
 }
]
````
