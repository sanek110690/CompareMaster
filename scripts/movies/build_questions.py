# -*- coding: utf-8 -*-
"""Generate app/src/movies/assets/questions-{ru,en}.json for the movies edition.

Fact tuple (10 fields) lives in facts_*.py:
(id, title_en, title_ru, director_en, director_ru, year,
 country, genre, blurp_en, blurp_ru)

Per fact, exactly 4 question forms:
  1. Who directed X?              (options: director names)
  2. In what year did X come out? (options: years)
  3. Which film did Y direct?     (unique directors only;
     otherwise: which country is X from)
  4. What genre is X?             (options: genres)

Distractors come from the global fact pools. correctIndex and difficulty
cycle 0..3 / 1..4 evenly across the pack. Explanation = fact blurp,
truncated to 70 chars.

Usage: python scripts/movies/build_questions.py
"""
import json
import os
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from facts_a import FACTS_A
from facts_b import FACTS_B
from facts_c import FACTS_C
from facts_d import FACTS_D
from facts_e import FACTS_E
from facts_f import FACTS_F
from facts_g import FACTS_G
from facts_tv import FACTS_TV
from facts_h import FACTS_H
from facts_i import FACTS_I
from facts_j import FACTS_J
from facts_k import FACTS_K

FACTS = FACTS_A + FACTS_B + FACTS_C + FACTS_D + FACTS_E + FACTS_F \
    + FACTS_G + FACTS_TV + FACTS_H + FACTS_I + FACTS_J + FACTS_K

COUNTRY_RU = {
    "USA": "США", "UK": "Великобритания", "France": "Франция",
    "Germany": "Германия", "Italy": "Италия", "Japan": "Япония",
    "South Korea": "Южная Корея", "Spain": "Испания", "Mexico": "Мексика",
    "Brazil": "Бразилия", "Iran": "Иран", "Algeria": "Алжир",
    "Australia": "Австралия", "Canada": "Канада", "Chile": "Чили",
    "Hong Kong": "Гонконг", "Taiwan": "Тайвань",
    "Czechoslovakia": "Чехословакия", "Sweden": "Швеция",
    "Poland": "Польша", "USSR": "СССР",
}
GENRE_RU = {
    "drama": "драма", "comedy": "комедия", "crime": "криминал",
    "thriller": "триллер", "horror": "ужасы", "scifi": "фантастика",
    "action": "боевик", "western": "вестерн", "animation": "анимация",
    "musical": "мюзикл", "adventure": "приключения", "war": "военный",
    "romance": "романтика", "fantasy": "фэнтези",
}

OUT_DIR = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "..", "app", "src", "movies", "assets"))


def norm(s):
    s = " ".join(str(s).split()).rstrip(".")
    return unicodedata.normalize("NFKC", s).casefold()


def genre_label(genre, lang):
    if lang == "en":
        return {"scifi": "science fiction"}.get(genre, genre)
    return GENRE_RU[genre]


def pick_distractors(correct, pool, n=3):
    c = norm(correct)
    out, seen = [], {c}
    for v in pool:
        k = norm(v)
        if k in seen:
            continue
        seen.add(k)
        out.append(v)
        if len(out) == n:
            return out
    raise ValueError("not enough distractors for %r" % correct)


def main():
    # Global pools (first-seen order, stable).
    dirs_en, dirs_ru, years = [], [], []
    countries_en, countries_ru, genres_en, genres_ru = [], [], [], []
    titles_en, titles_ru = [], []
    for (fid, t_en, t_ru, d_en, d_ru, y, c, g, be, br) in FACTS:
        t_en, t_ru = t_en.strip(), t_ru.strip()
        if t_en not in titles_en:
            titles_en.append(t_en)
        if t_ru not in titles_ru:
            titles_ru.append(t_ru)
        if d_en not in dirs_en:
            dirs_en.append(d_en)
        if d_ru not in dirs_ru:
            dirs_ru.append(d_ru)
        ys = str(y)
        if ys not in years:
            years.append(ys)
        if c not in countries_en:
            countries_en.append(c)
        cru = COUNTRY_RU.get(c, c)
        if cru not in countries_ru:
            countries_ru.append(cru)
        gle, glr = genre_label(g, "en"), genre_label(g, "ru")
        if gle not in genres_en:
            genres_en.append(gle)
        if glr not in genres_ru:
            genres_ru.append(glr)

    dir_counts = {}
    for f in FACTS:
        dir_counts[f[3]] = dir_counts.get(f[3], 0) + 1

    packs = {}
    for lang in ("en", "ru"):
        qs = []
        for (fid, t_en, t_ru, d_en, d_ru, y, c, g, be, br) in FACTS:
            t_en, t_ru = t_en.strip(), t_ru.strip()
            title = t_en if lang == "en" else t_ru
            director = d_en if lang == "en" else d_ru
            country = c if lang == "en" else COUNTRY_RU.get(c, c)
            genre = genre_label(g, lang)
            blurb = (be if lang == "en" else br).strip()

            forms = [
                ("Who directed %s?" % title if lang == "en"
                 else "Кто снял фильм %s?" % title,
                 director,
                 pick_distractors(director, dirs_en if lang == "en" else dirs_ru),
                 blurb),
                ("In what year did %s come out?" % title if lang == "en"
                 else "В каком году вышел фильм %s?" % title,
                 str(y), pick_distractors(str(y), years), blurb),
                ("What genre is %s?" % title if lang == "en"
                 else "Жанр фильма %s — ...?" % title,
                 genre,
                 pick_distractors(genre, genres_en if lang == "en" else genres_ru),
                 blurb),
            ]
            if dir_counts.get(d_en, 0) == 1:
                forms.insert(2, (
                    "Which film did %s direct?" % d_en if lang == "en"
                    else "Какой фильм снял %s?" % d_ru,
                    title,
                    pick_distractors(title, titles_en if lang == "en" else titles_ru),
                    blurb))
            else:
                forms.insert(2, (
                    "Which country does %s come from?" % title if lang == "en"
                    else "Из какой страны фильм %s?" % title,
                    country,
                    pick_distractors(country, countries_en if lang == "en" else countries_ru),
                    blurb))

            for text, correct, distractors, expl in forms:
                ci = len(qs) % 4
                opts = list(distractors)
                opts.insert(ci, correct)
                qs.append({
                    "id": "q%03d" % (len(qs) + 1),
                    "text": text,
                    "options": opts,
                    "correctIndex": ci,
                    "explanation": expl[:70],
                    "difficulty": (len(qs) % 4) + 1,
                })
        packs[lang] = {
            "packId": "quiz-movies-%s-v1" % lang,
            "name": "Movies & Series" if lang == "en" else "Кино и сериалы",
            "version": 1,
            "language": lang,
            "questions": qs,
        }

    os.makedirs(OUT_DIR, exist_ok=True)
    for lang in ("en", "ru"):
        path = os.path.join(OUT_DIR, "questions-%s.json" % lang)
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(packs[lang], fh, ensure_ascii=False, indent=2)
        n = len(packs[lang]["questions"])
        print("%s: %d questions -> %s" % (lang, n, path))


if __name__ == "__main__":
    main()
