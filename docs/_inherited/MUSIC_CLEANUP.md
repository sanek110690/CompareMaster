# Music pack — список для финальной чистки

Черновик рабочих заметок по ручной переделке музыкальных вопросов
(`app/src/music/assets/questions-ru.json` / `questions-en.json`).
Чистка выполняется отдельным проходом после того, как будут применены все
присланные пачки. Диапазон ручной переделки на 30.11.2026: **q2181–q2420**.

## 0. ✅ Очистка дублирующихся альбомов/песен (30.11.2026)

Заменено **266 дублей** → **266 новых уникальных вопросов** в 38 группах.
Все группы, где один и тот же альбом/песня были правильным ответом 7–12 раз,
расчищены: оставлен 1 лучший вопрос, остальные заменены на новые факты
(оба языка — RU+EN). Жанровые/десятилетние ответы («1990s», «Metal», и т.п.)
не трогали — это нормальная ситуация для викторины.

| # | Группа (ответ) | Было | Стало | Замен | Жанр |
|---|---|---|---|---|---|
| 1 | The Girl from Ipanema (Stan Getz / Jobim) | 12 | 1 | 11 | jazz |
| 2 | Hotel California (Eagles) | 10 | 1 | 9 | rock |
| 3 | Switched-On Bach (Wendy Carlos) | 10 | 1 | 9 | classical |
| 4 | The Köln Concert (Keith Jarrett) | 9 | 1 | 8 | jazz |
| 5 | Either/Or (Elliott Smith) | 9 | 1 | 8 | rock |
| 6 | Toxicity (System of a Down) | 9 | 1 | 8 | metal |
| 7 | Space Is the Place (Sun Ra) | 9 | 1 | 8 | jazz |
| 8 | Pink Moon (Nick Drake) | 9 | 1 | 8 | folk |
| 9 | Mama Said Knock You Out (LL Cool J) | 9 | 1 | 8 | hiphop |
| 10 | Operation: Mindcrime (Queensrÿche) | 9 | 1 | 8 | metal |
| 11 | Born to Run (Springsteen → Elliott Smith) | 7 | 0 | 7 | rock |
| 12 | Aqualung (Jethro Tull) | 8 | 1 | 7 | rock |
| 13 | Mr. Tambourine Man (The Byrds) | 9 | 1 | 8 | rock |
| 14 | Balls to the Wall (Accept) | 9 | 1 | 8 | metal |
| 15 | Follow the Leader (Korn) | 8 | 1 | 7 | metal |
| 16 | The Art of War (Sabaton) | 8 | 1 | 7 | metal |
| 17 | Begin the Beguine (Artie Shaw) | 8 | 1 | 7 | jazz |
| 18 | Getz/Gilberto | 8 | 1 | 7 | jazz |
| 19 | Paranoid (Black Sabbath) | 7 | 1 | 6 | metal |
| 20 | West End Girls (Pet Shop Boys) | 7 | 1 | 6 | pop |
| 21 | Sweet Dreams (Are Made of This) (Eurythmics) | 7 | 1 | 6 | pop |
| 22 | Oxygène (Jean-Michel Jarre) | 7 | 1 | 6 | electronic |
| 23 | The Fat of the Land (The Prodigy) | 7 | 0 | 7 | electronic |
| 24 | See You Again (Wiz Khalifa / Charlie Puth) | 7 | 0 | 7 | hiphop |
| 25 | Believe (Cher) | 7 | 1 | 6 | pop |
| 26 | Don't Worry, Be Happy (Bobby McFerrin) | 7 | 1 | 6 | pop |
| 27 | Music for 18 Musicians (Steve Reich) | 8 | 1 | 6 | classical |
| 28 | Can't Slow Down (Lionel Richie) | 7 | 1 | 6 | pop |
| 29 | Ensiferum | 7 | 1 | 6 | metal |
| 30 | Savage (Megan Thee Stallion) | 7 | 0 | 7 | hiphop |
| 31 | Gothic (Paradise Lost) | 7 | 1 | 6 | metal |
| 32 | Leftism (Leftfield) | 7 | 1 | 6 | electronic |
| 33 | Ten (Pearl Jam) | 6 | 0 | 6 | rock |
| 34 | The Big Gundown (John Zorn) | 7 | 1 | 6 | jazz |
| 35 | Capital Punishment (Big Pun) | 7 | 1 | 6 | hiphop |
| 36 | Ricky Martin | 7 | 1 | 6 | pop |
| 37 | Vibraphone (инструмент) | 7 | 1 | 6 | jazz |
| 38 | Detroit techno (жанр) | 7 | 1 | 6 | electronic |

**Скрипты замен** — `scripts/fix_*.py` (оставлены в репозитории).

## 1. Логические ошибки (править обязательно)

- **q2318** — два правильных ответа. Вопрос «Какую песню записали The Doobie
  Brothers?»: и `Long Train Runnin'` (A), и `What a Fool Believes` (B) — песни
  Doobie Brothers. Заменить дистриктор A на песню другого артиста
  (например `Sultans of Swing`, `Hotel California`, `Reelin' in the Years`).

- **q2289** — RU и EN про разные альбомы + противоречие в RU.
  - RU: «…выпустили в 1996 году» → ответ `The Art of War`, а объяснение говорит
    «выпущенный в 1997 году».
  - EN: «Which album helped … become famous?» → `E. 1999 Eternal` (1995).
  - Решение: выбрать один факт (вероятно `E. 1999 Eternal`, 1995 — прорыв) и
    синхронизировать RU+EN, убрать расхождение года.

## 2. Точные / почти дословные дубли (оставить один, второй заменить)

| Оставить (нарративный) | Заменить | Факт |
|---|---|---|
| q2189 или q2223 | второй | Herbie Hancock 1973 → `Head Hunters` |
| q2201 или q2288 | второй | Pat Metheny → `Bright Size Life` |
| q2259 или q2354 | второй | Bobby McFerrin → `Don't Worry, Be Happy` |
| q2270 / q2344 / **q2397** | оставить один из трёх | Lionel Richie 1983 → `Can't Slow Down` |
| q2301 или q2342 | второй | Ricky Martin → `Livin' la Vida Loca` |
| q2326 или q2339 | второй | Iron Maiden → `The Trooper` |
| q2317 или q2364 | второй (текст идентичен) | Ludacris 2003 → `Chicken-n-Beer` |
| q2307 или q2392 | второй (текст идентичен) | John McLaughlin → `Mahavishnu Orchestra` |
| q2291 или q2393 | второй (текст идентичен) | Bruno Mars → 16 «Грэмми» |
| q2194 или q2370 | второй (текст идентичен) | Tyler, The Creator 2021 → `Call Me If You Get Lost` |
| q2200 или q2376 | второй (текст идентичен) | Queens of the Stone Age → 0 «Грэмми» |
| q2346 или q2406 | второй | Run-DMC 1986 → `Raising Hell` |
| q2276 или q2404 / q2394 | оставить один | Keith Jarrett → `The Köln Concert` |
| q2273 или q2417 | второй | Ludacris → `Move Bitch` |

## 3. На проверку по фактам (не блокирует)

- **q2322** — John Lennon: 7 «Грэмми» (включая The Beatles) — уточнить по
  профилю Recording Academy (счёт зависит от учёта наград с группой).
- Числовые ответы на «сколько» (Bruno Mars 16, Jay-Z 25, Kanye 24, Elton 5,
  Phil Collins 8) — свериться с Recording Academy на дату релиза пака.
