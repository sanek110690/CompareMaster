#!/usr/bin/env python3
"""Fix 47 style-template questions (rock genre): replace instrument options with band names.

The generator for rock "style and sound" template questions failed to substitute
the correct musician name. Options are ['bass','drums','vocals','guitar'] instead of
real musician/band names. Fix: use the band name from the explanation as the correct answer,
and other rock bands as distractors.
"""

import json, os, re
import random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_style_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

instruments_set = {'бас', 'барабаны', 'вокал', 'гитара', 'bass', 'drums', 'vocals', 'guitar'}

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # 1. Find broken questions (all options are instruments)
    broken = []
    for q in qs:
        opts_lower = set(o.lower() for o in q.get('options', []))
        if opts_lower.issubset(instruments_set) and len(opts_lower) >= 4:
            broken.append(q)
    
    log(f'{lang}: {len(broken)} broken questions')
    
    # 2. Extract band names from explanations of ALL rock questions for the distractor pool
    band_pool = []
    for q in qs:
        expl = q.get('explanation', '')
        if lang == 'ru':
            m = re.match(r'^(.+?)\s*[—–-]\s*(?:рок|метал|гранж|поп|панк|альтернатив|индастриал|стоунер|дэт|блэк|пауэр|фолк|трэш|ню|металкор|джен|грайндкор|симфо|прогрессив|мелодик)', expl)
        else:
            m = re.match(r'^(.+?)\s+is\s+(?:a|an)\s+(?:rock|metal|grunge|pop|punk|alternative|industrial|stoner|death|black|power|folk|thrash|nu|metalcore|djent|grindcore|sympho|progressive|melodic)', expl, re.IGNORECASE)
        if m:
            band = m.group(1).strip()
            if band and len(band) > 2:
                band_pool.append(band)
    
    # Unique band names
    band_pool = list(set(band_pool))
    log(f'  Band pool: {len(band_pool)} unique bands')
    
    fixed = 0
    for q in broken:
        expl = q.get('explanation', '')
        
        # Extract correct band name
        if lang == 'ru':
            m = re.match(r'^(.+?)\s*[—–-]', expl)
        else:
            m = re.match(r'^(.+?)\s+is\s+(?:a|an)\s+', expl, re.IGNORECASE)
        
        if not m:
            log(f'  SKIP {q["id"]} (no band name in "{expl[:50]}")')
            continue
        
        correct_band = m.group(1).strip()
        
        # Pick 3 different rock bands as distractors
        candidates = [b for b in band_pool if b.lower() != correct_band.lower()]
        if len(candidates) < 3:
            log(f'  SKIP {q["id"]} (only {len(candidates)} distractors)')
            continue
        
        distractors = random.sample(candidates, 3)
        
        # Build options with correct at position 0 then shuffle
        new_opts = [correct_band] + distractors
        random.shuffle(new_opts)
        new_ci = new_opts.index(correct_band)
        
        old_opts_str = str(q['options'])
        q['options'] = new_opts
        q['correctIndex'] = new_ci
        
        fixed += 1
        log(f'  FIX {q["id"]}: [{old_opts_str[:40]}...] -> ci={new_ci} "{correct_band}"')
    
    if fixed > 0:
        # Write safely via temp file
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp, path)
        # Verify
        with open(path, 'r', encoding='utf-8') as f:
            verify = json.load(f)
        log(f'  Saved: {len(verify["questions"])} questions, {fixed} fixed')
    
    log('')

OUT.close()
print(f'Done - see fix_style_report.txt')