# ZGames — сайт студии и заглушка «Синевы»

Сайт независимой игровой студии **ZGames** (она же Z.Games / ZGAMES) и отдельная страница-заглушка игры **«Синева»**, которая находится в разработке.

**Живой адрес:** https://zgamesru.github.io/

---

## Адреса

| Что | Адрес | Где живёт |
|---|---|---|
| Сайт студии ZGames | https://zgamesru.github.io/ | этот репозиторий, ветка `main`, корень |
| Политика сайта ZGames | https://zgamesru.github.io/privacy.html | этот репозиторий |
| Заглушка игры «Синева» | https://zgamesru.github.io/sineva/ | этот репозиторий, папка `sineva/` |
| Документы «Синевы» (пока заглушка) | https://zgamesru.github.io/sineva/privacy.html | этот репозиторий |
| Safe Zone Runner — сайт игры | https://zgamesru.github.io/SafeZoneRunner2.5D/ | папка `SafeZoneRunner2.5D/` этого репозитория (ветка `main`) |
| Документы Safe Zone Runner | https://zgamesru.github.io/SafeZoneRunner2.5D/legal.html | там же; старые URL политики и согласий сохранены |
| Профиль студии ZGames в RuStore | https://www.rustore.ru/catalog/developer/knq2dt | RuStore; сюда ведут все RuStore-кнопки на сайте студии и на заглушке «Синевы» |
| Карточка Safe Zone Runner в RuStore | https://www.rustore.ru/catalog/app/com.zgames.safezonerunner | RuStore; прямая ссылка оставлена только на сайте Safe Zone Runner |

Почему «Синева» лежит в корневом репозитории: имя `zgamesru/Sineva` уже занято приватным Unity-проектом игры, а красивый адрес `/sineva/` получается без отдельного репозитория и без коллизий. Папка `sineva/` полностью автономна (свои стили, скрипт, шрифты, картинки, манифест) — когда понадобится отдельный репозиторий или домен, её можно перенести целиком и поменять ссылки в корне.

## Официальные площадки ZGames

Источник — `D:\IT\ZGames\marketing\ZGames\Marketing\SafeZoneRunner\00_Source\PROFILES_REGISTRY.md` (обновлён 21.12.2026) и данные Workdesk/Studio по TikTok и Threads (подключены 26.12.2026).

| Площадка | Официальная ссылка |
|---|---|
| Instagram | https://www.instagram.com/zgamesru/ |
| ВКонтакте | https://vk.ru/zgamesru |
| YouTube | https://www.youtube.com/@zgames-ru |
| Telegram | https://t.me/zgamesru |
| TikTok | https://www.tiktok.com/@zgamesru |
| Threads | https://www.threads.com/@zgamesru |
| RuStore (профиль студии) | https://www.rustore.ru/catalog/developer/knq2dt |

**Почему ссылки оставлены.** На 28.12.2026 в России запрещена реклама на заблокированных ресурсах (в Instagram — с 01.09.2025; для Telegram и YouTube переходный период заканчивается 01.01.2027), но справочные ссылки на собственные официальные страницы и информирование о своей деятельности не запрещены. На сайте это нейтральные контакты в подвалах и контактном блоке, без рекламных призывов; Instagram и Threads сопровождаются примечанием о Meta Platforms Inc. Это практический разбор, а не юридическое заключение.

Источники: [Т—Ж о запрете рекламы в Instagram и на заблокированных сайтах](https://t-j.ru/ads-ban/), [Т—Ж о рекламе в Telegram и YouTube с 01.01.2027](https://t-j.ru/telegram-youtube-ads/), [PPT.ru об Instagram в 2026 году](https://ppt.ru/columns/advokat-pro-biznes/kak-razmeshchat-kontent-v-instagram-v-2026-godu), внутренний [аудит рекламных рисков](../marketing/ZGames/Marketing/SafeZoneRunner/08_Final_Report/advertising_compliance_audit_2026-12-25.md).

Примечание: Instagram и Threads принадлежат Meta Platforms Inc., деятельность которой признана экстремистской и запрещена на территории Российской Федерации.

---

## Структура

```
site/
├─ index.html              — сайт студии: hero, игры, студия, контакты
├─ styles.css              — дизайн-система ZGames, адаптив, reveal, документы, 404
├─ script.js               — меню, scrollspy, reveal, параллакс обложек, копирование почты
├─ privacy.html            — политика конфиденциальности информационного сайта
├─ 404.html                — кастомная страница «Этот мир ещё не создан»
├─ site.webmanifest        — PWA-манифест сайта студии
├─ robots.txt, sitemap.xml — индексация (sitemap включает сайт, «Синеву» и документы Safe Zone Runner)
├─ .nojekyll               — отключает Jekyll на GitHub Pages
├─ assets/
│  ├─ brand/               — единый логотип ZGames «Игровой мир в круге» (80 и 680 px), иконки, favicon, og-cover.jpg 1200×630
│  ├─ safezone/            — cover.webp, hero.webp, icon.webp для карточки Safe Zone Runner
│  ├─ sineva/              — cover.webp (логотип-обложка) для карточки «Синевы» в играх ZGames
│  └─ fonts/               — Oswald 600/700, Golos Text 500/600 + OFL-лицензии
├─ sineva/                 — автономный мини-сайт «Синевы» (см. ниже)
├─ SafeZoneRunner2.5D/     — лендинг Safe Zone Runner и его документы (тот же репозиторий, ветка main)
├─ SafeZoneRunner-YandexGames/ — отдельные документы версии для Yandex Games
├─ go/                     — UTM-редиректы для соцсетей и партнёров
├─ app-ads.txt             — файл для рекламных сетей
├─ tools/
│  ├─ prepare_assets.py    — сборка WebP, иконок и favicon из исходников
│  ├─ render_og.py         — рендер OG-обложек 1200×630 через headless Chrome
│  ├─ og-company.html      — макет OG-обложки студии
│  └─ og-sineva.html       — макет OG-обложки «Синевы»
├─ .gitignore
└─ README.md
```

### Папка `sineva/`

```
sineva/
├─ index.html        — заглушка: «игра в разработке», мир, статус; раздел кадров скрыт (`hidden`)
├─ styles.css        — холодная палитра, туман, Cormorant Garamond + Golos + Oswald
├─ sineva.js         — кнопка «Написать разработчику» (копирование почты + mailto на телефоне), reveal, шапка, скрытая галерея/лайтбокс
├─ privacy.html      — политика конфиденциальности игры «Синева» (честная заглушка на время разработки)
├─ site.webmanifest
└─ assets/
   ├─ cover.webp             — ключевой арт, 1000×1000
   ├─ zgames-mark.webp       — знак ZGames для шапки/футера
   ├─ icon-192/512.png, apple-touch-icon.png, favicon.ico, favicon-32.png
   ├─ og-cover.jpg           — 1200×630
   ├─ noise.png              — лёгкое зерно
   ├─ fonts/                 — Cormorant Garamond 600 (normal/italic, кириллица), Golos, Oswald, OFL-лицензии
   └─ screens/               — 6 кадров прототипа: pond-lanterns, homeground, finale (1280×720),
                               kitchen (640×700), interior-ui, pond-ui (601×666); сейчас скрыты, файлы оставлены на будущее
```

---

## Что важно знать о контенте

### Safe Zone Runner

Карточка ведёт на сайт игры (`SafeZoneRunner2.5D/` в этом же репозитории), кнопка «Все игры в RuStore» — на профиль студии в RuStore (`catalog/developer/knq2dt`), ссылка «Документы» — на `SafeZoneRunner2.5D/legal.html`. Изображение карточки — ключевой арт Safe Zone Runner (не скриншот).

Все RuStore-ссылки на сайте студии (карточка, контакты, подвал, JSON-LD) ведут на профиль студии. На самом лендинге Safe Zone Runner (`SafeZoneRunner2.5D/index.html`) RuStore-ссылки по-прежнему ведут на карточку игры `com.zgames.safezonerunner`; его подвал дополнен блоком «Соцсети» и ссылкой «Студия ZGames», примечанием о Meta и обновлённым JSON-LD.

Старые адреса политики (`/SafeZoneRunner2.5D/privacy_policy.html`, `consent_analytics.html`, `consent_ads.html`) **не переносились и не менялись** — на них ссылается приложение. В подвале сайта игры добавлена ссылка на студию ZGames.

Соцсети и площадки: на сайте студии — все шесть соцсетей в контактах, мобильном меню, отдельной колонке подвала и JSON-LD `sameAs`; на «Синеве» — все шесть и RuStore в подвале и издателе JSON-LD; на лендинге Safe Zone Runner — все шесть в новой колонке «Соцсети» подвала и в `publisher.sameAs` JSON-LD. Instagram (`@zgamesru`) и Threads помечены примечанием о Meta в подвалах и политиках.

### «Синева»

Игра в активной разработке. На заглушке опубликованы только безопасные для публики вещи:

- статус «в разработке», без даты релиза и без ложных кнопок скачивания;
- описание мира (тихий постапокалипсис, память, дом, цвет, без врагов и оружия);
- статусы разработки: мир и героиня — в работе; главы 1 («Свет в окнах») и 2 («Старый пруд») — прототип готов; релиз в RuStore — дата не объявлена;
- заглушка политики конфиденциальности: сайт-заглушка не использует cookie/аналитику, а полная политика приложения появится к публичному релизу.

**Кадры из игры временно убраны.** Раздел «Из разработки» (`section#shots`) остался в коде, но скрыт атрибутом `hidden` (и `.s-shots[hidden] { display: none; }`); файлы шести кадров лежат в `sineva/assets/screens/`, JS галереи/лайтбокса — в `sineva/sineva.js`. В шапке и hero больше нет пункта «Кадры» и кнопки «Первые кадры», в видимом тексте упоминаний кадров нет. Нумерация разделов сейчас: `01 — Мир игры`, `02 — Статус`.

На сайте студии в карточке «Синевы» вместо кадра геймплея (`pond.webp`) теперь стоит логотип-обложка игры (`assets/sineva/cover.webp`); файл `assets/sineva/pond.webp` удалён и больше не генерируется.

**Кнопка «Написать разработчику».** На компьютере клик копирует `Z.Games0@yandex.ru` в буфер и показывает подтверждение «Почта скопирована: …» — без «мёртвого» перехода в почтовый клиент. На телефоне дополнительно срабатывает обычный `mailto:` и открывается почтовое приложение; подтверждение остаётся на странице. Если буфер недоступен, показывается адрес и просьба скопировать вручную.

Дата обновления статуса на странице — **18.12.2026**.

### Правовые страницы

- `privacy.html` — политика **сайта** ZGames: сайт информационный, без cookie, аналитики, форм и трекеров; описана обработка писем на `Z.Games0@yandex.ru` и технических данных GitHub Pages.
- `sineva/privacy.html` — политика **игры «Синева»** на время разработки (сайт-заглушка + будущее приложение).
- Документы Safe Zone Runner лежат в `SafeZoneRunner2.5D/` (политика, согласия, `legal.html`); ссылки на них — в подвале и на странице игры.

---

## Локальный предпросмотр

```powershell
python -m http.server 4180 --bind 127.0.0.1 --directory "D:\IT\ZGames\site"
```

Открыть: http://127.0.0.1:4180/ и http://127.0.0.1:4180/sineva/

Локально открываются все страницы сайта, включая `/SafeZoneRunner2.5D/` и `/sineva/`: стили, скрипты и ассеты работают без сборщика. Внешние ссылки на соцсети и RuStore требуют интернет-доступа и проверяются отдельно.

---

## Как обновлять

### 1. Когда «Синева» выйдет или изменится статус

1. В `index.html` (корень):
   - у обложки `hero-cover--sineva` заменить бейдж «В разработке» на «Уже в RuStore» (класс `cover-badge--live`), при желании поменять `href` на сайт игры;
   - в карточке `#sinevaTitle` заменить статус `status--soon` на `status--live`, бейдж «В разработке» на «В RuStore», текст «Скоро в RuStore» — на ссылку скачивания, поправить `game-kicker`, `game-desc`, `chips`;
   - обновить тикер и футер («Синева» → «уже в RuStore»).
2. В `sineva/index.html` заменить статус-заглушку на полноценную страницу игры: убрать пометки «заглушка», блок «Статус разработки» заменить на релизный блок, добавить кнопку RuStore, обновить `og-cover`.
3. Полную политику конфиденциальности приложения положить в `sineva/privacy.html`, обновить дату и `sitemap.xml`.
4. Если для игры появится отдельный репозиторий/домен — перенести папку `sineva/` целиком, поправить ссылки в корне и `sitemap.xml`, настроить редирект со старого `/sineva/`.

### 2. Вернуть кадры «Синевы», когда они будут готовы

1. В `sineva/index.html` у `section#shots` убрать атрибут `hidden` (и обновить комментарий над секцией).
2. Вернуть в шапку пункт «Кадры» (`<a href="#shots">Кадры</a>`) и кнопку «Первые кадры» в `.s-hero__actions`.
3. Вернуть разделу «Статус» номер `03` (сейчас `02`), чтобы нумерация снова шла `01 → 02 → 03`.
4. При желании заменить картинки в `sineva/assets/screens/` через `tools/prepare_assets.py`; лайтбокс и стрелки уже работают.
5. Если нужно снова показать геймплей в карточке «Синевы» на сайте студии — вернуть `assets/sineva/pond.webp` в `prepare_assets.py`, заменить `src` у `.game--sineva .game-stage__img` и подобрать `object-position`.

### 3. Новая игра в портфеле

Добавьте карточку в `#games` по образцу Safe Zone Runner / «Синевы», обложку в `assets/<game>/`, при необходимости — новую папку-сайт и документы, затем обновите hero-обложки, тикер, футер и `sitemap.xml`.

### 4. Тексты и ссылки

Общие ссылки сейчас продублированы в разметке (без сборщика). При смене почты, RuStore-адреса или ника GitHub ищите по:

`Z.Games0@yandex.ru`, `catalog/developer/knq2dt`, `catalog/app/com.zgames.safezonerunner` (только на сайте Safe Zone Runner), `instagram.com/zgamesru`, `threads.com/@zgamesru`, `vk.ru/zgamesru`, `youtube.com/@zgames-ru`, `t.me/zgamesru`, `tiktok.com/@zgamesru`, `github.com/zgamesru`, `zgamesru.github.io`.

### 5. Правки дизайна

Палитра и типографика — в начале `styles.css` (переменные `--bg`, `--orange`, `--ice`, `--font-display`, `--font-body`). У «Синевы» — собственные токены `--s-*` в `sineva/styles.css`.

---

## Ассеты и генерация

Исходники:

- логотипы ZGames — `D:\IT\ZGames\Logo` (скрипт также понимает старое имя `Лого`):
  - `Логотип Z Games_ игровой мир в круге-1.png` — **единый логотип компании** (много миров): шапка, подвал, документы, 404, иконки, favicon, OG и знак ZGames на заглушке «Синевы»; в блоке студии — он же крупно;
  - `Металлическая эмблема Z GAMES-2.png` — в архиве, на сайте больше не используется;
  - `Постапокалиптический логотип ZGames.png` — в архиве, на сайте не используется (чтобы не путать её с Safe Zone Runner);
- материалы Safe Zone Runner — `D:\IT\Safe Zone Runner\landing\assets`;
- кадры «Синевы» — исходники из приватного Unity-проекта `zgamesru/Sineva` (`Docs/screenshots/*` и `Assets/Sprites/UI/Синева_ лунный домик в лесу.png`), рабочие копии — в `D:\IT\ZGames\source_assets\sineva`.

Пересборка:

```powershell
python -X utf8 "D:\IT\ZGames\site\tools\prepare_assets.py"
python -X utf8 "D:\IT\ZGames\site\tools\render_og.py"
```

`prepare_assets.py` требует Pillow; сохраняет пропорции (меняет только ширину с округлением высоты), а квадратные иконки делает центральной обрезкой. `render_og.py` требует Pillow и Chrome/Chromium/Edge (путь можно задать в `CHROME_PATH`).

Шрифты: Oswald и Golos Text — OFL (файлы лицензий лежат рядом), Cormorant Garamond — OFL (`sineva/assets/fonts/OFL-CormorantGaramond.txt`). Все шрифты локальные, без Google Fonts в рантайме.

---

## Проверено

- Все страницы и ассеты отдают 200; изображения загружаются, битых нет.
- Изображения не растягиваются: обложки и иконки сохраняют пропорции (включая квадратные логотипы 80×80); проверка `object-fit: fill` + сравнение отношения сторон — без расхождений.
- Горизонтального переполнения нет на ширинах 320–1920 px; на 320 px заголовки и кнопки перестраиваются.
- Интерактив: мобильное меню (фокус, `inert`, `Esc`, возврат фокуса, шесть соцсетей и RuStore в подвале меню), копирование e-mail с тостом, scrollspy, reveal, параллакс обложек.
- Кнопка «Написать разработчику» на десктопе копирует почту и показывает подтверждение; на телефоне `mailto:` остаётся обычной ссылкой и открывает почтовое приложение.
- «Синева»: скрытый раздел кадров не отображается, не занимает место и не загружает скриншоты (включая lightbox); в видимой части нет «Кадров», «Первых кадров» и упоминаний съёмки; статус — `02`; три кнопки статуса помещаются в строку на десктопе и стопкой на телефоне.
- Все RuStore-ссылки на сайте студии и «Синеве» ведут на `catalog/developer/knq2dt`; на сайте Safe Zone Runner ссылка на карточку приложения не менялась.
- Все шесть площадок (Instagram, ВКонтакте, YouTube, Telegram, TikTok, Threads) присутствуют на сайте студии в контактах, мобильном меню, колонке «Соцсети» подвала и `sameAs`; Instagram и Threads сопровождаются примечанием о Meta. На «Синеве» шесть соцсетей и RuStore — в подвале и `publisher.sameAs`; на Safe Zone Runner — новая колонка «Соцсети» в подвале и `publisher.sameAs`.
- Внешние ссылки проверены 28.12.2026: Instagram — 200 (редирект на страницу входа), ВКонтакте, YouTube, Telegram, TikTok, RuStore и GitHub — 200; Threads — HTTP 429 (ограничение сервиса, URL взят из официального Workdesk/Studio).
- `prefers-reduced-motion`: анимации отключаются, контент остаётся видимым.
- Проверены `privacy.html`, `sineva/privacy.html`, `404.html` (включая 404 на вложенном пути), `robots.txt`, `sitemap.xml`, `site.webmanifest`.
- OG-обложки 1200×630 проверены визуально; JSON-LD валиден.

---

## Публикация

Корневой сайт — это **user site** GitHub Pages в репозитории `zgamesru/zgamesru.github.io` (ветка `main`). Он автоматически публикуется в корень `https://zgamesru.github.io/`, поэтому не переименовывайте репозиторий. В этом же репозитории лежат `sineva/`, `SafeZoneRunner2.5D/`, `SafeZoneRunner-YandexGames/` и `go/`.

Обновление:

```powershell
cd "D:\IT\ZGames\site"
git add -A
git commit -m "Update ZGames site"
git push origin main
```

После отправки дайте GitHub Pages 1–2 минуты; проверьте `https://zgamesru.github.io/?v=...` с очисткой кэша (`Ctrl+F5`). Если менялись только страницы, достаточно обычного обновления; старые версии `styles.css`/`script.js` можно сбросить параметром `?v=YYYYMMDD` в `index.html`, как это сделано на сайте Safe Zone Runner.

> **Не удаляйте** `privacy.html`, `sineva/privacy.html` и почту `Z.Games0@yandex.ru` без замены: на политику сайта ссылается подвал, на документы — карточки и приложение. Старые URL документов Safe Zone Runner (`/SafeZoneRunner2.5D/privacy_policy.html`, `/consent_analytics.html`, `/consent_ads.html`) лежат в `SafeZoneRunner2.5D/` этого репозитория и должны оставаться доступными.

Проверка после деплоя:

```powershell
curl.exe -sI https://zgamesru.github.io/ | Select-Object -First 5
curl.exe -sI https://zgamesru.github.io/sineva/ | Select-Object -First 5
curl.exe -sI https://zgamesru.github.io/privacy.html | Select-Object -First 5
curl.exe -sI https://zgamesru.github.io/sineva/privacy.html | Select-Object -First 5
```
