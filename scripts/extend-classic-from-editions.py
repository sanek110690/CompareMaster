#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Расширение classic: +1000 вопросов из изданий animals/famous/inventions/movies.

Требования (см. AGENTS.md и журнал PROJECT_STATE):
- Новые id продолжают нумерацию: q3001..q4000 (q3000 был последним).
- Без повторов с classic: точное совпадение текста (ru/en), похожая форма
  вопроса (Jaccard токенов), совпадающий ответ при частичном совпадении,
  либо почти идентичное объяснение (одинаковый факт, другая форма).
- Разные сложности: по 250 на difficulty 1..4 суммарно.
- ru/en синхронно: один и тот же вопрос получает один id в обоих языках.
- Скрипт идемпотентен: classic сначала обрезается до BASE_COUNT, поэтому
  повторный запуск не наслаивает расширения.

Запуск: python scripts/extend-classic-from-editions.py
"""

import collections
import io
import json
import random
import re

BASE_COUNT = 3000          # последний исходный id — q3000
TARGET = 1000              # сколько добавить
SOURCES = ["animals", "famous", "inventions", "movies"]
SEED = 20261125

STOP = set(
    "какой какая какое какие каков какого каком какую кто что где когда сколько "
    "этот эта эти это для или был была было были чем кем чего чему этот".split()
)


def load_pack(flavor, lang):
    path = "app/src/%s/assets/questions-%s.json" % (flavor, lang)
    with io.open(path, encoding="utf-8") as f:
        return json.load(f)


def save_pack(flavor, lang, pack):
    path = "app/src/%s/assets/questions-%s.json" % (flavor, lang)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write("\n")


def norm(text):
    text = text.lower().replace("ё", "е")
    text = re.sub(r"[«»\"'`.,:;!?()\[\]{}—–\-…]", " ", text)
    return " ".join(text.split())


def toks(text):
    return {w for w in norm(text).split() if len(w) >= 4 and w not in STOP}


def jac(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def answers_equal(a, b):
    if not a or not b:
        return False
    return a == b or a < b or b < a


class Ref:
    __slots__ = ("ts", "es", "ans")

    def __init__(self, q_ru):
        self.ts = toks(q_ru["text"])
        self.es = toks(q_ru["explanation"])
        self.ans = toks(q_ru["options"][q_ru["correctIndex"]])


class DedupeIndex:
    """Инвертированный индекс по токенам ru-текста: быстрый поиск похожих."""

    def __init__(self):
        self.by_token = collections.defaultdict(list)
        self.texts_ru = set()
        self.texts_en = set()

    def add(self, q_ru, q_en, ref=None):
        ref = ref or Ref(q_ru)
        self.texts_ru.add(norm(q_ru["text"]))
        self.texts_en.add(norm(q_en["text"]))
        for t in ref.ts:
            self.by_token[t].append(ref)

    def match(self, q_ru, q_en):
        """Возвращает причину дубля или None."""
        if norm(q_ru["text"]) in self.texts_ru or norm(q_en["text"]) in self.texts_en:
            return "exact"
        ts = toks(q_ru["text"])
        es = toks(q_ru["explanation"])
        ans = toks(q_ru["options"][q_ru["correctIndex"]])
        seen = set()
        for t in ts:
            for ref in self.by_token.get(t, ()):
                if id(ref) in seen:
                    continue
                seen.add(id(ref))
                jq = jac(ts, ref.ts)
                if jq >= 0.50:
                    return "question %.2f" % jq
                if jq >= 0.45 and answers_equal(ans, ref.ans):
                    return "answer %.2f" % jq
                if jq >= 0.30 and jac(es, ref.es) >= 0.60:
                    return "explanation %.2f" % jq
        return None


def main():
    classic = {lang: load_pack("classic", lang) for lang in ("ru", "en")}

    base = {lang: classic[lang]["questions"][:BASE_COUNT] for lang in ("ru", "en")}
    for lang in ("ru", "en"):
        if len(classic[lang]["questions"]) < BASE_COUNT:
            raise SystemExit("classic/%s: вопросов меньше %d" % (lang, BASE_COUNT))

    # Исходная база как ссылка для дедупликации.
    index = DedupeIndex()
    for q_ru, q_en in zip(base["ru"], base["en"]):
        index.add(q_ru, q_en)

    rng = random.Random(SEED)
    picked = []            # [(q_ru, q_en, flavor)]
    per_source = {s: 0 for s in SOURCES}
    stats = collections.Counter()

    # Пулы кандидатов по изданиям и сложностям.
    pools = {}
    for flavor in SOURCES:
        pack_ru = load_pack(flavor, "ru")["questions"]
        pack_en = load_pack(flavor, "en")["questions"]
        if len(pack_ru) != len(pack_en):
            raise SystemExit("%s: разные размеры ru/en" % flavor)

        pool = collections.defaultdict(list)
        for q_ru, q_en in zip(pack_ru, pack_en):
            if q_ru["id"] != q_en["id"]:
                raise SystemExit("%s: ru/en id рассинхронизированы (%s/%s)"
                                 % (flavor, q_ru["id"], q_en["id"]))
            if index.match(q_ru, q_en):
                stats["dup_" + flavor] += 1
                continue
            pool[q_ru["difficulty"]].append((q_ru, q_en))

        for d in pool:
            rng.shuffle(pool[d])
        pools[flavor] = pool

    # Дубли проверяем и в момент отбора: внутри animals/famous есть повторы
    # текстов (в т.ч. разные формы одного факта), которых не видно при
    # сборке пула. Добор идёт по кругу изданий, чтобы все были представлены.
    def take(flavor, d):
        pool = pools[flavor][d]
        while pool:
            q_ru, q_en = pool.pop()
            if index.match(q_ru, q_en):
                stats["dup_" + flavor] += 1
                continue
            index.add(q_ru, q_en)
            picked.append((q_ru, q_en, flavor))
            per_source[flavor] += 1
            stats["dif_%d" % d] += 1
            return True
        return False

    # Ровно TARGET/4 на каждую сложность; издания идут по кругу.
    per_difficulty = TARGET // 4
    for d in (1, 2, 3, 4):
        remaining = per_difficulty
        while remaining > 0:
            progressed = False
            for flavor in SOURCES:
                if remaining == 0:
                    break
                if take(flavor, d):
                    remaining -= 1
                    progressed = True
            if not progressed:
                raise SystemExit("сложность %d: не хватило кандидатов" % d)

    if len(picked) != TARGET:
        raise SystemExit("не хватило кандидатов: %d/%d" % (len(picked), TARGET))

    new_ru, new_en = [], []
    for i, (q_ru, q_en, _flavor) in enumerate(picked, start=1):
        qid = "q%03d" % (BASE_COUNT + i)
        for src, dst in ((q_ru, new_ru), (q_en, new_en)):
            text = src["text"]
            # В inventions.ru вопросы оформлены как «предмет — кто изобрёл?»;
            # для classic поднимаем первую кириллическую букву в регистр.
            # Латинские аббревиатуры (pH-метр, Wi-Fi) не трогаем.
            if text and ("а" <= text[0] <= "я" or text[0] == "ё"):
                text = text[0].upper() + text[1:]
            item = {
                "id": qid,
                "text": text,
                "options": list(src["options"]),
                "correctIndex": src["correctIndex"],
                "explanation": src["explanation"],
                "difficulty": src["difficulty"],
            }
            dst.append(item)

    for lang, extra in (("ru", new_ru), ("en", new_en)):
        pack = classic[lang]
        pack["questions"] = base[lang] + extra
        pack["packId"] = "quiz-classic-%s-v3" % lang
        pack["version"] = 3
        save_pack("classic", lang, pack)

    print("добавлено: %d (по изданиям: %s)" % (len(picked), dict(per_source)))
    print("сложности: %s" % dict(sorted(
        (int(k.split("_")[1]), v) for k, v in stats.items() if k.startswith("dif_"))))
    print("отброшено как дубли: %s" % dict(sorted(
        (k.split("_", 1)[1], v) for k, v in stats.items() if k.startswith("dup_"))))
    print("итого classic: %d вопросов, ids q001..q%03d"
          % (BASE_COUNT + len(picked), BASE_COUNT + len(picked)))


if __name__ == "__main__":
    main()
