#!/usr/bin/env python3
"""Fix 47 style-template questions where options are instruments instead of band/musician names.

Strategy: extract the correct band name from the explanation (e.g. "Radiohead is a rock band"),
then use that + 3 other bands from the same genre as distractors.
"""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_style_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

instruments_ru = {'бас', 'барабаны', 'вокал', 'гитара'}

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Find broken questions: options = {бас, барабаны, вокал, гитара} (with Cyrillic mix)
    broken = []
    for q in qs:
        opts_set = set(o.lower() for o in q.get('options', []))
        # Check if options are instruments (any language variant)
        if opts_set & instruments_ru or opts_set & {'bass', 'drums', 'vocals', 'guitar'}:
            # Actually check more precisely: are ALL options instruments?
            all_instruments = opts_set.issubset(instruments_ru | {'bass', 'drums', 'vocals', 'guitar'})
            if all_instruments and 'своим стилем' in q.get('text', '').lower() or 'known for their style' in q.get('text', '').lower():
                broken.append(q)
    
    log(f'{lang}: {len(broken)} broken questions')
    
    # Build a pool of band names from good style questions for distractors
    good_bands = []
    for q in qs:
        if q not in broken:
            expl = q.get('explanation', '')
            # Extract band name: text before " — " or " is a "
            if lang == 'ru':
                match = re.match(r'^(.+?)\s*[——-]\s*(?:рок|метал|гранж|поп|панк|альтернатив|индастриал|стоунер|дэт|блэк|пауэр|фолк|трэш|ню|металкор|джен|грайндкор|симфо|прогрессив|мелодик)', expl)
            else:
                match = re.match(r'^(.+?)\s+is\s+(?:a|an)\s+(?:rock|metal|grunge|pop|punk|alternative|industrial|stoner|death|black|power|folk|thrash|nu|metalcore|djent|grindcore|sympho|progressive|melodic)', expl, re.IGNORECASE)
            if match:
                band = match.group(1).strip()
                if band and len(band) > 2:
                    good_bands.append(band)
    
    log(f'  Band name pool: {len(good_bands)} entries')
    
    fixed = 0
    for q in broken:
        expl = q.get('explanation', '')
        
        # Extract band name from explanation
        if lang == 'ru':
            match = re.match(r'^(.+?)\s*[——-]\s*(?:рок|метал|гранж|поп|панк|альтернатив|индастриал|стоунер|дэт|блэк|пауэр|фолк|трэш|ню|металкор|джен|грайндкор|симфо|прогрессив|мелодик)', expl)
        else:
            match = re.match(r'^(.+?)\s+is\s+(?:a|an)\s+(?:rock|metal|grunge|pop|punk|alternative|industrial|stoner|death|black|power|folk|thrash|nu|metalcore|djent|grindcore|sympho|progressive|melodic)', expl, re.IGNORECASE)
        
        if not match:
            log(f'  SKIP {q["id"]}: cannot extract band from "{expl[:60]}"')
            continue
        
        correct_band = match.group(1).strip()
        
        # Pick 3 distractors from good_bands, excluding correct band
        distractors = [b for b in good_bands if b != correct_band]
        import random
        random.shuffle(distractors)
        distractors = distractors[:3]
        
        if len(distractors) < 3:
            log(f'  SKIP {q["id"]}: not enough distractors')
            continue
        
        # Build options: correct band at index 0, distractors shuffled
        new_opts = [correct_band] + distractors
        random.shuffle(new_opts)
        new_ci = new_opts.index(correct_band)
        
        old_opts = q['options'].copy()
        old_ci = q['correctIndex']
        
        q['options'] = new_opts
        q['correctIndex'] = new_ci
        
        fixed += 1
        log(f'  FIX {q["id"]}: "{old_opts[0]}"... -> "{correct_band}" (ci {old_ci} -> {new_ci})')
    
    if fixed > 0:
        tmp_path = path + '.tmp'
        with open(tmp_path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp_path, path)
        log(f'Saved {lang}: {fixed} fixes')
    
    log('')

OUT.close()
print(f'Done - see fix_style_report.txt')