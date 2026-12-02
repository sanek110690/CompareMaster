#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Генератор questions-*.json для flavor «inventions».
Читает факты из facts.py + facts_more.py, генерирует по 4 формы вопроса
на каждый факт, раскладывает correctIndex и difficulty равномерно,
валидирует и пишет два JSON (en/ru).
"""

import json, os, sys
from itertools import cycle
from textwrap import dedent

# Принудительно UTF-8 для вывода в консоль Windows.
sys.stdout = open(sys.stdout.fileno(), mode="w", encoding="utf8", closefd=False)

# Факты вынесены в отдельный модуль.
from facts import FACTS as BASE_FACTS
from facts_more import EXTRA_FACTS
from i18n_ru import INV_RU, WHO_RU, COUNTRY_RU

FACTS = BASE_FACTS + EXTRA_FACTS


# ── Русские/английские переводы категорий ──
CAT_EN = {
    "trnsp": "transportation", "nav": "navigation", "write": "writing",
    "comm": "communication", "med": "medicine", "pow": "power",
    "home": "home", "sci": "science", "sound": "sound",
    "art": "art", "war": "warfare", "comp": "computing",
    "time": "timekeeping", "food": "food",
}
CAT_RU = {
    "trnsp": "транспорт", "nav": "навигация", "write": "письменность",
    "comm": "связь", "med": "медицина", "pow": "энергия",
    "home": "дом", "sci": "наука", "sound": "звук",
    "art": "искусство", "war": "военное дело", "comp": "вычисления",
    "time": "время", "food": "еда",
}


def fmt_year(val):
    if isinstance(val, int):
        if val < 0:
            return f"{abs(val)} BC"
        return f"{val}"
    return str(val)


def fmt_year_ru(val):
    if isinstance(val, int):
        if val < 0:
            return f"{abs(val)} г. до н. э."
        return f"{val} год"
    return val


def _pick(correct, preferred, fallback, n=3):
    """Возвращает n разных значений, отличных от correct: сначала из preferred,
    затем из fallback. Гарантирует уникальность и отсутствие повтора correct."""
    out = []
    seen = {correct}
    for src in (preferred, fallback):
        for v in src:
            if v not in seen and v.strip():
                out.append(v)
                seen.add(v)
                if len(out) == n:
                    return out
    # На случай катастрофической нехватки — добиваем безопасным запасным.
    filler = ["option A", "option B", "option C"]
    for v in filler:
        if v not in seen:
            out.append(v)
            seen.add(v)
            if len(out) == n:
                return out
    return out[:n]


def generate_questions():
    """Генерирует 4 вопроса на каждый факт: Who / When / What / Category.
    Все варианты ответа гарантированно разные и не совпадают с правильным."""
    out = []
    # Глобальные пулы для отвлекателей.
    all_who = []
    all_years_en = []
    all_years_ru = []
    all_inv = []
    for f in FACTS:
        if f[2] not in all_who:
            all_who.append(f[2])
        ye = fmt_year(f[3])
        if ye not in all_years_en:
            all_years_en.append(ye)
        yr = fmt_year_ru(f[3])
        if yr not in all_years_ru:
            all_years_ru.append(yr)
        if f[1] not in all_inv:
            all_inv.append(f[1])
    all_cats_en = []
    all_cats_ru = []
    for f in FACTS:
        ce = CAT_EN.get(f[5], f[5])
        cr = CAT_RU.get(f[5], f[5])
        if ce not in all_cats_en:
            all_cats_en.append(ce)
        if cr not in all_cats_ru:
            all_cats_ru.append(cr)

    # Кто встречается в нескольких фактах — вопрос «что изобрёл X?» был бы
    # неоднозначным. Для таких фактов задаём вопрос о стране.
    who_counts = {}
    for f in FACTS:
        who_counts[f[2]] = who_counts.get(f[2], 0) + 1
    all_countries = []
    for f in FACTS:
        if f[4] not in all_countries:
            all_countries.append(f[4])

    # Русские глобальные пулы для отвлекателей.
    all_who_ru = [WHO_RU[f[2]] for f in FACTS]
    all_who_ru = list(dict.fromkeys(all_who_ru))
    all_inv_ru = [INV_RU[f[1]] for f in FACTS]
    all_inv_ru = list(dict.fromkeys(all_inv_ru))
    all_country_ru = [COUNTRY_RU[f[4]] for f in FACTS]
    all_country_ru = list(dict.fromkeys(all_country_ru))

    for idx, f in enumerate(FACTS):
        fid, invention, who, year, country, cat, blurp_en, blurp_ru = f
        yr = fmt_year(year)
        yr_ru = fmt_year_ru(year)
        ce = CAT_EN.get(cat, cat)
        cr = CAT_RU.get(cat, cat)
        inv_ru = INV_RU[invention]
        who_ru = WHO_RU[who]
        country_ru = COUNTRY_RU[country]

        same = [x for x in FACTS if x[0] != fid and x[5] == cat]

        # 1. Кто изобрёл X? (варианты — имена)
        who_dist_en = _pick(who, [x[2] for x in same], all_who)
        who_dist_ru = _pick(who_ru, [WHO_RU[x[2]] for x in same], all_who_ru)
        out.append((
            f"Who invented {invention}?", f"{inv_ru} — кто изобрёл?",
            [who] + who_dist_en, [who_ru] + who_dist_ru,
            0, blurp_en, blurp_ru
        ))

        # 2. В каком году изобрели X? (варианты — годы)
        pref_en = [fmt_year(x[3]) for x in same]
        pref_ru = [fmt_year_ru(x[3]) for x in same]
        year_dist_en = _pick(yr, pref_en, all_years_en)
        year_dist_ru = _pick(yr_ru, pref_ru, all_years_ru)
        out.append((
            f"In what year was {invention} invented?",
            f"{inv_ru} — в каком году изобрели?",
            [yr] + year_dist_en, [yr_ru] + year_dist_ru,
            0, blurp_en, blurp_ru
        ))

        # 3. Что изобрёл {who}? — только если who уникален.
        if who_counts[who] == 1:
            inv_dist_en = _pick(invention, [x[1] for x in same], all_inv)
            inv_dist_ru = _pick(inv_ru, [INV_RU[x[1]] for x in same], all_inv_ru)
            out.append((
                f"What invention was created by {who}?",
                f"{who_ru} — что создано?",
                [invention] + inv_dist_en, [inv_ru] + inv_dist_ru,
                0, blurp_en, blurp_ru
            ))
        else:
            # В какой стране изобрели X? (варианты — страны)
            c_dist_en = _pick(country, [x[4] for x in same], all_countries)
            c_dist_ru = _pick(country_ru, [COUNTRY_RU[x[4]] for x in same], all_country_ru)
            out.append((
                f"In which country was {invention} invented?",
                f"{inv_ru} — в какой стране изобрели?",
                [country] + c_dist_en, [country_ru] + c_dist_ru,
                0, blurp_en, blurp_ru
            ))

        # 4. К какой категории относится X? (варианты — другие категории)
        cat_dist_en = _pick(ce, [], all_cats_en)
        cat_dist_ru = _pick(cr, [], all_cats_ru)
        out.append((
            f"What category does {invention} belong to?",
            f"{inv_ru} — к какой категории отнести?",
            [ce] + cat_dist_en, [cr] + cat_dist_ru,
            0, f"This is in the {ce} category.", f"Это относится к категории «{cr}»."
        ))
    return out


def build_pack(lang, questions):
    """Собирает pack JSON для одного языка с балансировкой correctIndex и difficulty."""
    out = []
    for idx, q in enumerate(questions):
        text_en, text_ru, opts_en, opts_ru, _, exp_en, exp_ru = q
        difficulty = (idx % 4) + 1
        correct_idx = idx % 4  # равномерно 0..3
        if lang == "en":
            text, opts, exp = text_en, opts_en, exp_en
        else:
            text, opts, exp = text_ru, opts_ru, exp_ru
        # Ставим правильный ответ на позицию correct_idx, отвлекатели вокруг него
        correct_ans = opts[0]
        distractors = opts[1:]
        rotated = distractors[:correct_idx] + [correct_ans] + distractors[correct_idx:]
        out.append({
            "id": "q%03d" % (idx + 1),
            "text": text,
            "options": rotated,
            "correctIndex": correct_idx,
            "explanation": exp[:70],
            "difficulty": difficulty,
        })
    return {
        "packId": f"quiz-inventions-{lang}-v1",
        "name": "Inventions & Technology" if lang == "en" else "Изобретения и техника",
        "version": 1,
        "language": lang,
        "questions": out,
    }


def validate(pack, lang):
    errors = []
    for q in pack["questions"]:
        if len(q["options"]) != 4:
            errors.append(f"{q['id']}: не 4 варианта")
        if q["correctIndex"] not in (0, 1, 2, 3):
            errors.append(f"{q['id']}: correctIndex вне 0..3")
        if len(q["explanation"]) > 70:
            errors.append(f"{q['id']}: explanation {len(q['explanation'])} > 70")
        if not q["text"].strip():
            errors.append(f"{q['id']}: пустой текст")
        for o in q["options"]:
            if not o.strip():
                errors.append(f"{q['id']}: пустой вариант")
    return errors


def main():
    questions = generate_questions()
    print(f"Всего сгенерировано вопросов: {len(questions)}")

    out_dir = os.path.normpath(os.path.join(
        os.path.dirname(__file__), "..", "..", "app", "src", "inventions", "assets"))
    os.makedirs(out_dir, exist_ok=True)

    for lang in ("en", "ru"):
        pack = build_pack(lang, questions)
        errs = validate(pack, lang)
        if errs:
            for e in errs[:10]:
                print(f"  ! [{lang}] {e}")
            sys.exit(1)
        path = os.path.join(out_dir, f"questions-{lang}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(pack, f, ensure_ascii=False, indent=2)
        print(f"[{lang}] записано {len(pack['questions'])} вопросов -> {path}")

    # Статистика
    with open(out_dir + "/questions-en.json") as f:
        p = json.load(f)
    dist_ci = {}
    dist_d = {}
    for q in p["questions"]:
        dist_ci[q["correctIndex"]] = dist_ci.get(q["correctIndex"], 0) + 1
        dist_d[q["difficulty"]] = dist_d.get(q["difficulty"], 0) + 1
    print(f"correctIndex: {dist_ci}")
    print(f"difficulty:   {dist_d}")
    print("Готово.")


if __name__ == "__main__":
    main()
