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
| Safe Zone Runner — сайт игры | https://zgamesru.github.io/SafeZoneRunner2.5D/ | отдельный репозиторий `zgamesru/SafeZoneRunner2.5D`, ветка `gh-pages` |
| Документы Safe Zone Runner | https://zgamesru.github.io/SafeZoneRunner2.5D/legal.html | там же; старые URL политики и согласий сохранены |
| Карточка Safe Zone Runner в RuStore | https://www.rustore.ru/catalog/app/com.zgames.safezonerunner | RuStore |

Почему «Синева» лежит в корневом репозитории: имя `zgamesru/Sineva` уже занято приватным Unity-проектом игры, а красивый адрес `/sineva/` получается без отдельного репозитория и без коллизий. Папка `sineva/` полностью автономна (свои стили, скрипт, шрифты, картинки, манифест) — когда понадобится отдельный репозиторий или домен, её можно перенести целиком и поменять ссылки в корне.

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
│  ├─ brand/               — эмблема ZGames (основная и маленькая), «игровой мир в круге», иконки, favicon, og-cover.jpg 1200×630
│  ├─ safezone/            — cover.webp, hero.webp, icon.webp для карточки Safe Zone Runner
│  ├─ sineva/              — cover.webp и pond.webp для карточки «Синевы» в играх ZGames
│  └─ fonts/               — Oswald 600/700, Golos Text 500/600 + OFL-лицензии
├─ sineva/                 — автономный мини-сайт «Синевы» (см. ниже)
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
├─ index.html        — заглушка: «игра в разработке», мир, первые кадры (6 шт. с лайтбоксом), статус
├─ styles.css        — холодная палитра, туман, Cormorant Garamond + Golos + Oswald
├─ sineva.js         — галерея/лайтбокс, reveal, шапка
├─ privacy.html      — политика конфиденциальности игры «Синева» (честная заглушка на время разработки)
├─ site.webmanifest
└─ assets/
   ├─ cover.webp             — ключевой арт, 1000×1000
   ├─ zgames-mark.webp       — знак ZGames для шапки/футера
   ├─ icon-192/512.png, apple-touch-icon.png, favicon.ico, favicon-32.png
   ├─ og-cover.jpg           — 1200×630
   ├─ noise.png              — лёгкое зерно
   ├─ fonts/                 — Cormorant Garamond 600 (normal/italic, кириллица), Golos, Oswald, OFL-лицензии
   └─ screens/               — pond-lanterns (1280×720), homeground (1280×720), finale (1280×720),
                               kitchen (640×700), interior-ui (601×666), pond-ui (601×666)
```

---

## Что важно знать о контенте

### Safe Zone Runner

Карточка ведёт на отдельный сайт игры (`SafeZoneRunner2.5D/`), кнопка «Скачать» — на прямую карточку RuStore `com.zgames.safezonerunner`, ссылка «Документы» — на `SafeZoneRunner2.5D/legal.html`.

Старые адреса политики (`/SafeZoneRunner2.5D/privacy_policy.html`, `consent_analytics.html`, `consent_ads.html`) **не переносились и не менялись** — на них ссылается приложение. В подвале сайта игры добавлена ссылка на студию ZGames.

### «Синева»

Игра в активной разработке. На заглушке опубликованы только безопасные для публики вещи:

- статус «в разработке», без даты релиза и без ложных кнопок скачивания;
- описание мира (тихий постапокалипсис, память, дом, цвет, без врагов и оружия);
- шесть ранних кадров прототипа из `Docs/screenshots` Unity-проекта, с пометкой «финальный вид может измениться»;
- статусы разработки: мир и героиня — в работе; главы 1 («Свет в окнах») и 2 («Старый пруд») — прототип готов; релиз в RuStore — дата не объявлена;
- заглушка политики конфиденциальности: сайт-заглушка не использует cookie/аналитику, а полная политика приложения появится к публичному релизу.

Дата обновления статуса на странице — **18.12.2026**.

### Правовые страницы

- `privacy.html` — политика **сайта** ZGames: сайт информационный, без cookie, аналитики, форм и трекеров; описана обработка писем на `Z.Games0@yandex.ru` и технических данных GitHub Pages.
- `sineva/privacy.html` — политика **игры «Синева»** на время разработки (сайт-заглушка + будущее приложение).
- Документы Safe Zone Runner не дублируются в корне — только ссылки на отдельный сайт игры.

---

## Локальный предпросмотр

```powershell
python -m http.server 4180 --bind 127.0.0.1 --directory "D:\IT\ZGames\site"
```

Открыть: http://127.0.0.1:4180/ и http://127.0.0.1:4180/sineva/

Локально не будут открываться только межпроектные ссылки `/SafeZoneRunner2.5D/...` — они живут в отдельном репозитории и проверяются на GitHub Pages. Все остальные страницы, стили, скрипты и ассеты работают без сборщика и внешних запросов.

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

### 2. Новая игра в портфеле

Добавьте карточку в `#games` по образцу Safe Zone Runner / «Синевы», обложку в `assets/<game>/`, при необходимости — новую папку-сайт и документы, затем обновите hero-обложки, тикер, футер и `sitemap.xml`.

### 3. Тексты и ссылки

Общие ссылки сейчас продублированы в разметке (без сборщика). При смене почты, RuStore-адреса или ника GitHub ищите по:

`Z.Games0@yandex.ru`, `com.zgames.safezonerunner`, `github.com/zgamesru`, `zgamesru.github.io`.

### 4. Правки дизайна

Палитра и типографика — в начале `styles.css` (переменные `--bg`, `--orange`, `--ice`, `--font-display`, `--font-body`). У «Синевы» — собственные токены `--s-*` в `sineva/styles.css`.

---

## Ассеты и генерация

Исходники:

- логотипы ZGames — `D:\IT\ZGames\Logo` (скрипт также понимает старое имя `Лого`):
  - `Металлическая эмблема Z GAMES-2.png` — основная эмблема (шапка, футер, 404, иконки, OG);
  - `Логотип Z Games_ игровой мир в круге-1.png` — иллюстрация «Разные миры. Одна студия.» в блоке студии;
  - `Постапокалиптический логотип ZGames.png` — лежит в архиве логотипов, на сайте студии не используется (чтобы не путать её с Safe Zone Runner);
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
- Изображения не растягиваются: обложки и кадры сохраняют пропорции; проверка `object-fit: fill` + сравнение отношения сторон — без расхождений.
- Горизонтального переполнения нет на ширинах 320–1920 px; на 320 px заголовки и кнопки перестраиваются.
- Интерактив: мобильное меню (фокус, `inert`, `Esc`, возврат фокуса), лайтбокс «Синевы» (стрелки, `Esc`, клик по фону, возврат фокуса), копирование e-mail с тостом, scrollspy, reveal, параллакс обложек.
- `prefers-reduced-motion`: анимации отключаются, контент остаётся видимым.
- Проверены `privacy.html`, `sineva/privacy.html`, `404.html` (включая 404 на вложенном пути), `robots.txt`, `sitemap.xml`, `site.webmanifest`.
- OG-обложки 1200×630 проверены визуально; JSON-LD валиден.

---

## Публикация

Корневой сайт — это **user site** GitHub Pages в репозитории `zgamesru/zgamesru.github.io` (ветка `main`). Он автоматически публикуется в корень `https://zgamesru.github.io/`, поэтому не переименовывайте репозиторий. Safe Zone Runner остаётся отдельным project site в `zgamesru/SafeZoneRunner2.5D` (ветка `gh-pages`) и не затрагивается.

Обновление:

```powershell
cd "D:\IT\ZGames\site"
git add -A
git commit -m "Update ZGames site"
git push origin main
```

После отправки дайте GitHub Pages 1–2 минуты; проверьте `https://zgamesru.github.io/?v=...` с очисткой кэша (`Ctrl+F5`). Если менялись только страницы, достаточно обычного обновления; старые версии `styles.css`/`script.js` можно сбросить параметром `?v=YYYYMMDD` в `index.html`, как это сделано на сайте Safe Zone Runner.

> **Не удаляйте** `privacy.html`, `sineva/privacy.html` и почту `Z.Games0@yandex.ru` без замены: на политику сайта ссылается подвал, на документы — карточки и приложение. Старые URL документов Safe Zone Runner (`/SafeZoneRunner2.5D/privacy_policy.html`, `/consent_analytics.html`, `/consent_ads.html`) живут в отдельном репозитории и должны оставаться доступными.

Проверка после деплоя:

```powershell
curl.exe -sI https://zgamesru.github.io/ | Select-Object -First 5
curl.exe -sI https://zgamesru.github.io/sineva/ | Select-Object -First 5
curl.exe -sI https://zgamesru.github.io/privacy.html | Select-Object -First 5
curl.exe -sI https://zgamesru.github.io/sineva/privacy.html | Select-Object -First 5
```
