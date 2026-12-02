# Сборщик пакетов вопросов «Викторина».
#
# Читает файлы тем из каталога пака (каждый экспортирует QUESTIONS: list[dict]),
# нумерует вопросы СКВОЗНЫМИ id q001…qNNN в каноническом порядке тем пака
# и собирает questions-ru.json / questions-en.json в assets flavor'а,
# плюс полный список картинок (docs/<pack>-images-all.txt).
#
# Формат записи в теме (без ключа id — его выдаёт сборщик):
#   {"d": 1,
#    "ru": (text, [opt0..opt3], correctIndex, explanation),
#    "en": (text, [opt0..opt3], correctIndex, explanation)}
#
# Запуск: python tools/quiz_pack/build_questions.py
#   --pack classic    (какой пак собирать: classic | animals)
#   --flavor classic  (имя flavor'а для пути assets)
#   --version 1       (версия пакета)
#   --list-only       (только отчёт и список картинок, без записи JSON)
import argparse
import importlib
import json
import pathlib
import random
import re
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAX_TEXT = 200   # мягкий предел текста вопроса (симв.)
# С 2026-11-12 картинок в classic нет — объяснения можно писать развёрнуто;
# 300 — санитарный предел, чтобы текст не превращался в статью.
MAX_EXPL = 300
MAX_OPT = 100    # мягкий предел варианта (симв.)
ID_RE = re.compile(r'^q\d{3,4}$')

# Конфигурация паков: каталог данных, порядок тем, имена, id, файл списка картинок.
# with_images=False — в JSON не пишутся imageUrl/imagePosition (classic без картинок).
PACKS = {
    'classic': {
        'data_dir': 'quiz_data',
        'topic_order': ['sci', 'spa', 'geo', 'his', 'ani', 'spo', 'foo', 'tec'],
        'topic_label': {'sci': 'Наука', 'spa': 'Космос', 'geo': 'География', 'his': 'История',
                        'ani': 'Животные', 'spo': 'Спорт', 'foo': 'Еда', 'tec': 'Технологии'},
        'pack_id': 'quiz-classic',
        'pack_name': {'ru': 'Викторина: классика', 'en': 'Quiz: Classic'},
        'images_list': 'quiz-images-all.txt',
        'image_ext': '.jpg',
        'with_images': False,
    },
    'animals': {
        'data_dir': 'animals_data',
        'topic_order': ['mam', 'bir', 'sea', 'rep', 'ins', 'bab', 'eat', 'rec', 'hab', 'myt', 'gen'],
        'topic_label': {'mam': 'Млекопитающие', 'bir': 'Птицы', 'sea': 'Морские',
                        'rep': 'Рептилии и амфибии', 'ins': 'Насекомые', 'bab': 'Детёныши',
                        'eat': 'Охота и еда', 'rec': 'Рекорды', 'hab': 'Ареалы',
                        'myt': 'Мифы', 'gen': 'Общие факты'},
        'pack_id': 'quiz-animals',
        'pack_name': {'ru': 'Викторина: Животные', 'en': 'Animal Quiz'},
        'images_list': 'animals-images-all.txt',
        # WebP — как в изданиях TrueOrFalse после конвертации 2026-11-10: ~втрое легче JPG.
        'image_ext': '.webp',
        'with_images': True,
    },
    'famous': {
        'data_dir': 'famous_data',
        'topic_order': ['sci', 'inv', 'wri', 'art', 'mus', 'pol', 'exp', 'phi', 'act', 'spo'],
        'topic_label': {'sci': 'Учёные', 'inv': 'Изобретатели', 'wri': 'Писатели',
                        'art': 'Художники', 'mus': 'Музыканты', 'pol': 'Политики',
                        'exp': 'Первооткрыватели', 'phi': 'Философы',
                        'act': 'Актёры', 'spo': 'Спортсмены'},
        'pack_id': 'quiz-famous',
        'pack_name': {'ru': 'Викторина: Знаменитые люди', 'en': 'Famous People Quiz'},
        'images_list': 'famous-images-all.txt',
        'image_ext': '.webp',
        'with_images': True,
    },
}


def reconfigure_stdio():
    # Консоль Windows может быть cp1250/cp866 — принудительно UTF-8.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass


def load_topics(cfg):
    """Возвращает упорядоченный список (префикс, [файл → QUESTIONS]) в каноническом порядке тем."""
    data_dir = pathlib.Path(__file__).resolve().parent / cfg['data_dir']
    topic_order = cfg['topic_order']
    if not data_dir.exists():
        return []
    files = [f for f in data_dir.glob('*.py') if not f.name.startswith('_')]
    groups = {}
    for f in files:
        prefix = f.stem.split('_')[0]
        groups.setdefault(prefix, []).append(f)

    def file_key(f):
        suffix = f.stem.split('_', 1)[1] if '_' in f.stem else ''
        return int(suffix) if suffix.isdigit() else 0

    ordered = []
    for prefix in topic_order:
        group = groups.pop(prefix, None)
        if not group:
            continue
        modules = []
        for f in sorted(group, key=file_key):
            mod = importlib.import_module(cfg['data_dir'] + '.' + f.stem)
            modules.append((f.stem, mod.QUESTIONS))
        ordered.append((prefix, modules))
    for prefix in sorted(groups):  # темы вне канона — в конце с предупреждением
        print('ВНИМАНИЕ: тема ' + prefix + ' отсутствует в TOPIC_ORDER — ставлю в конец.')
        modules = [(f.stem, importlib.import_module(cfg['data_dir'] + '.' + f.stem).QUESTIONS)
                   for f in sorted(groups[prefix], key=lambda f: f.stem)]
        ordered.append((prefix, modules))
    return ordered


def flatten(ordered_topics):
    """Сквозной список записей в порядке тем/файлов."""
    flat = []
    for prefix, modules in ordered_topics:
        for _, questions in modules:
            for q in questions:
                flat.append((prefix, q))
    return flat


def validate(flat, errors):
    for index, (prefix, q) in enumerate(flat, start=1):
        qid = 'q%03d' % index
        tag = prefix + '/' + qid
        if 'id' in q:
            errors.append(tag + ': лишний ключ id — нумерацию выдаёт сборщик')
        d = q.get('d')
        if d not in (1, 2, 3, 4):
            errors.append(tag + ': сложность d вне 1..4')
        for lang in ('ru', 'en'):
            if lang not in q:
                errors.append(tag + ': нет языка ' + lang)
                continue
            item = q[lang]
            if not (isinstance(item, tuple) and len(item) == 4):
                errors.append(tag + '/' + lang + ': запись не (text, options, correct, expl)')
                continue
            text, options, correct, expl = item
            if len(options) != 4:
                errors.append(tag + '/' + lang + ': options != 4')
                continue
            if len(set(o.strip().lower() for o in options)) != 4:
                errors.append(tag + '/' + lang + ': повторяющиеся варианты')
            if not isinstance(correct, int) or not (0 <= correct <= 3):
                errors.append(tag + '/' + lang + ': correctIndex вне 0..3')
            if not text.strip() or not expl.strip():
                errors.append(tag + '/' + lang + ': пустой text/explanation')
            if len(text) > MAX_TEXT:
                errors.append(tag + '/' + lang + ': текст ' + str(len(text)) + ' > ' + str(MAX_TEXT))
            if len(expl) > MAX_EXPL:
                errors.append(tag + '/' + lang + ': объяснение ' + str(len(expl)) + ' > ' + str(MAX_EXPL))
            for o in options:
                if len(o) > MAX_OPT:
                    errors.append(tag + '/' + lang + ': вариант ' + str(len(o)) + ' > ' + str(MAX_OPT))
            if not text.rstrip().endswith(('?', ':', '.', '!', '…', '”', '"', '»')):
                errors.append(tag + '/' + lang + ': текст вопроса не заканчивается на ?/./:!… — ' + repr(text))
        # Позиция верного ответа должна совпадать в ru и en — иначе перестановка
        # вариантов на этапе сборки разъедет по языкам.
        if q.get('ru') and q.get('en') and q['ru'][2] != q['en'][2]:
            errors.append(tag + ': correctIndex в ru и en не совпадают')


def balance_options(item, index):
    """Детерминированно переставляет варианты записи (text, options, correct, expl).

    Правильный ответ равномерно гуляет по позициям 0..3 (цикл по номеру вопроса),
    остальные три варианта тасуются seeded-генератором — пересборка даёт тот же
    результат. Нужна, потому что авторы данных пишут верный вариант первым,
    а приложение варианты не перемешивает: без балансировки игрок быстро
    замечает, что «правильный — первый».
    """
    text, options, correct, expl = item
    target = (index - 1) % 4
    others = [i for i in range(4) if i != correct]
    rnd = random.Random('quiz-option-balance:%d' % index)
    rnd.shuffle(others)
    perm = [0] * 4
    perm[target] = correct
    rest = [i for i in range(4) if i != target]
    for pos, src in zip(rest, others):
        perm[pos] = src
    return (text, [options[p] for p in perm], perm.index(correct), expl)


def main():
    reconfigure_stdio()
    ap = argparse.ArgumentParser()
    ap.add_argument('--pack', default='classic', choices=sorted(PACKS))
    ap.add_argument('--flavor', default=None,
                    help='имя flavor\'а для пути assets (по умолчанию = --pack)')
    ap.add_argument('--version', type=int, default=1)
    ap.add_argument('--list-only', action='store_true')
    args = ap.parse_args()

    cfg = PACKS[args.pack]
    flavor = args.flavor or args.pack

    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

    ordered_topics = load_topics(cfg)
    flat = flatten(ordered_topics)
    errors = []
    validate(flat, errors)

    total = len(flat)
    print('Пак: ' + args.pack + '  (flavor ' + flavor + ', версия ' + str(args.version) + ')')
    print('Темы:')
    start = 1
    for prefix, modules in ordered_topics:
        count = sum(len(qs) for _, qs in modules)
        per_diff = Counter(q.get('d') for _, qs in modules for q in qs)
        breakdown = '/'.join(str(per_diff.get(d, 0)) for d in (1, 2, 3, 4))
        print('  ' + cfg['topic_label'].get(prefix, prefix) + ' (' + prefix + '): ' + str(count) +
              '  q%03d–q%03d' % (start, start + count - 1) + '  d1/d2/d3/d4 = ' + breakdown)
        start += count
    per_diff = Counter(q.get('d') for _, q in flat)
    print('Всего: ' + str(total) + '  по сложности: ' + str(dict(sorted(per_diff.items(), key=lambda x: (x[0] is None, x[0])))))

    if errors:
        print('')
        print('ОШИБКИ (' + str(len(errors)) + '):')
        for e in errors[:60]:
            print('  ' + e)
        if len(errors) > 60:
            print('  … и ещё ' + str(len(errors) - 60))
        sys.exit(1)

    if not topics_present(ordered_topics):
        print('Нет файлов тем в ' + cfg['data_dir'] + '/ — нечего собирать.')
        sys.exit(1)

    # Список картинок: images/q001<ext> на каждый вопрос (только для паков с картинками).
    if cfg.get('with_images'):
        ext = cfg['image_ext']
        images = ['images/q%03d%s' % (i, ext) for i in range(1, total + 1)]
        docs_dir = ROOT / 'docs'
        docs_dir.mkdir(exist_ok=True)
        (docs_dir / cfg['images_list']).write_text('\n'.join(images) + '\n', encoding='utf-8')
        print('Список картинок: docs/' + cfg['images_list'] + ' (' + str(len(images)) + ' шт.)')
    else:
        print('Картинки: пакет без картинок (with_images = False)')

    if args.list_only:
        return

    assets = ROOT / 'app' / 'src' / flavor / 'assets'
    assets.mkdir(parents=True, exist_ok=True)

    balanced = {(i, lang): balance_options(q[lang], i)
                for i, (_, q) in enumerate(flat, start=1)
                for lang in ('ru', 'en')}

    for lang in ('ru', 'en'):
        pack = {
            'packId': cfg['pack_id'] + '-' + lang + '-v' + str(args.version),
            'name': cfg['pack_name'][lang],
            'version': args.version,
            'language': lang,
            'questions': [],
        }
        for index, (_, q) in enumerate(flat, start=1):
            entry = {
                'id': 'q%03d' % index,
                'text': balanced[(index, lang)][0],
                'options': list(balanced[(index, lang)][1]),
                'correctIndex': balanced[(index, lang)][2],
                'explanation': balanced[(index, lang)][3],
                'difficulty': q['d'],
            }
            if cfg.get('with_images'):
                entry['imageUrl'] = 'images/q%03d%s' % (index, cfg['image_ext'])
                entry['imagePosition'] = 'ANSWER'
            pack['questions'].append(entry)
        out = assets / ('questions-' + lang + '.json')
        out.write_text(json.dumps(pack, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(str(out.relative_to(ROOT)) + ': ' + str(len(pack['questions'])) + ' вопросов, ' + str(out.stat().st_size // 1024) + ' КБ')


def topics_present(ordered_topics):
    return any(True for _ in ordered_topics)


if __name__ == '__main__':
    main()
