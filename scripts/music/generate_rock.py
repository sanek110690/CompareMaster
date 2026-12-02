#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор 1000 вопросов по року из структурированных фактов.

Каждый «факт» — это словарь с артистом/группой, атрибутами и набором
шаблонов вопросов. Скрипт подставляет данные в шаблоны и получает
вариативные, художественные вопросы.

Запуск: python scripts/music/generate_rock.py
Вывод: обновляет TSV, сортирует по id.
"""

import io
import os
import sys

# Шаблоны для рока — типы вопросов с подстановками.
# {name} — группа/артист
# {member} — участник
# {role} — роль (гитарист, вокалист, etc)
# {album} — альбом
# {song} — песня
# {year} — год
# {fact} — дополнительный факт
# {answer} — правильный ответ
# {w1,w2,w3} — неверные ответы
# {expl} — объяснение

TEMPLATES_RU = """\
Какой гитарист группы {name} известен {fact}?
Какой вокалист группы {name} {fact}?
Какой альбом группы {name} {fact}?
Какую песню {name} {fact}?
Сколько {metric} у {name}?
В каком году {name} {fact}?
Какая группа {fact}?
Кто {role} в группе {name}?
Какой {role} писал {fact} для {name}?
Песня {song} группы {name} — {fact}.
"""

# Для каждого артиста — словарь атрибутов
ARTISTS = [
    {
        "name": "Queen",
        "en": "Queen",
        "member": "Фредди Меркьюри",
        "en_member": "Freddie Mercury",
        "role": "вокалист",
        "en_role": "vocalist",
        "album": "A Night at the Opera",
        "song": "Bohemian Rhapsody",
        "year": 1975,
        "fact": "родился в Занзибаре и имел четыре лишних резца, расширяющих диапазон голоса до 4 октав",
        "en_fact": "was born in Zanzibar and had four extra incisors extending his vocal range to 4 octaves",
        "album_fact": "записывался 3 недели и содержал оперную секцию из 180 наложений",
        "en_album_fact": "took 3 weeks to record and contained an operatic section with 180 overdubs",
    },
]

def generate_tsv():
    lines = []
    n = 1
    for artist in ARTISTS:
        name = artist["name"]
        en_name = artist["en"]
        
        # Вопрос про гитариста
        if "guitarist" in artist or True:
            pass
            
    return

if __name__ == "__main__":
    generate_tsv()