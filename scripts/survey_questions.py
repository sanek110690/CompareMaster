import json, os, random
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'survey_report.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    p = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    d = json.load(open(p, 'r', encoding='utf-8'))
    qs = d['questions']
    
    RPT.write(f"\n=== {lang}: {len(qs)} questions, packId={d.get('packId','?')} ===\n")
    
    album_q = sum(1 for q in qs if 'альбом' in q.get('text','').lower() or 'album' in q.get('text','').lower())
    year_q = sum(1 for q in qs if 'год' in q.get('text','').lower() or 'year' in q.get('text','').lower() or 'when' in q.get('text','').lower() or 'how old' in q.get('text','').lower())
    band_q = sum(1 for q in qs if 'групп' in q.get('text','').lower() or 'band' in q.get('text','').lower())
    granny = sum(1 for q in qs if 'грамми' in q.get('text','').lower() or 'грэмми' in q.get('text','').lower() or 'grammy' in q.get('text','').lower())
    died = sum(1 for q in qs if 'умер' in q.get('text','').lower() or 'died' in q.get('text','').lower() or 'смерт' in q.get('text','').lower() or 'death' in q.get('text','').lower())
    record = sum(1 for q in qs if 'рекорд' in q.get('text','').lower() or 'record' in q.get('text','').lower())
    singer = sum(1 for q in qs if 'солист' in q.get('text','').lower() or 'frontman' in q.get('text','').lower() or 'вокалист' in q.get('text','').lower())
    member = sum(1 for q in qs if 'участник' in q.get('text','').lower() or 'участников' in q.get('text','').lower() or 'member' in q.get('text','').lower() or 'members' in q.get('text','').lower() or 'people in' in q.get('text','').lower() or 'сколько' in q.get('text','').lower())
    
    RPT.write(f"  album questions: {album_q} ({100*album_q//len(qs)}%)\n")
    RPT.write(f"  year questions:  {year_q}\n")
    RPT.write(f"  band mentions:   {band_q}\n")
    RPT.write(f"  grammy:          {granny}\n")
    RPT.write(f"  died/death:      {died}\n")
    RPT.write(f"  frontman:        {singer}\n")
    RPT.write(f"  member count:    {member}\n")
    
    RPT.write(f"\n  10 random questions:\n")
    random.seed(42)
    for q in random.sample(qs, 10):
        opts = q.get('options',[])
        ci = q.get('correctIndex', -1)
        correct = opts[ci] if 0 <= ci < len(opts) else '?'
        RPT.write(f"    [{q['id']}] {q['text'][:70]} (correct: {correct})\n")
    
    RPT.write(f"\n  Questions with 'grammy'/'grammy':\n")
    for q in qs:
        txt = q.get('text','')
        if 'грамми' in txt.lower() or 'грэмми' in txt.lower() or 'grammy' in txt.lower():
            correct = q['options'][q['correctIndex']] if 0 <= q.get('correctIndex',-1) < len(q.get('options',[])) else '?'
            RPT.write(f"    [{q['id']}] {txt[:70]} (correct: {correct})\n")

RPT.close()
print('Done')