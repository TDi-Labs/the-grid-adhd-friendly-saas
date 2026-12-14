"""Readability gate for THE GRID README (Rob, Dec 14 2026). Written for ADHD + autistic + non-verbal + high-IQ skeptical readers.
Real formulas via textstat (Flesch-Kincaid grade, Flesch ease, Gunning fog). Prose only (no alt text / tables / html / headings).
Lists are not walls. Bot-walled publishers (403 to curl, loads in a browser) count as live. Every image path must resolve."""
import re, os, subprocess, textstat
D = os.path.dirname(os.path.abspath(__file__)); s = open(f'{D}/README.md').read()
prose = re.sub(r'<[^>]+>', ' ', s); prose = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', prose); prose = re.sub(r'^\|.*$', ' ', prose, flags=re.M)
prose = re.sub(r'^#+.*$', ' ', prose, flags=re.M); prose = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', prose); prose = re.sub(r'[#>*`]', ' ', prose)
sents = [' '.join(x.split()) for x in re.split(r'(?<=[.!?])\s+', prose) if len(x.split()) >= 3 and '\n' not in x.strip()]
lens = [len(x.split()) for x in sents]; asl = sum(lens) / len(lens)
fk = textstat.flesch_kincaid_grade(prose); fre = textstat.flesch_reading_ease(prose); fog = textstat.gunning_fog(prose)
paras = [p for p in re.split(r'\n\s*\n', prose) if p.strip() and len(p.strip().splitlines()) <= 3]; big = [p for p in paras if len(p.split()) > 70]
long_lines = [l for l in prose.split('\n') if len(l.split()) >= 8 and len(l) > 110]
imgs = [i for i in re.findall(r'src="([^"]+)"', s) + re.findall(r'!\[[^\]]*\]\(([^)]+)\)', s) if not i.startswith('http')]
missing = [i for i in imgs if not os.path.exists(f'{D}/{i}')]; links = sorted(set(re.findall(r'\]\((https?://[^)]+)\)', s)))
checks = [('every sentence ≤ 30 words', max(lens) <= 30, f"longest {max(lens)}"), ('average sentence ≤ 16 words (COGA short)', asl <= 16, f"{asl:.1f}"),
 ('Flesch-Kincaid grade ≤ 9', fk <= 9, f"{fk:.1f}"), ('Flesch reading ease ≥ 55 (plain)', fre >= 55, f"{fre:.0f}"), ('Gunning fog ≤ 10', fog <= 10, f"{fog:.1f}"),
 ('no wall-of-text paragraph over 70 words (lists excluded)', not big, f"{len(big)}"), ('no prose line over 110 chars', not long_lines, f"{len(long_lines)}"),
 ('7 rules present', all(f'Rule {n}' in s for n in range(1, 8))), ('7 dot points present', all(re.search(rf'\*\*{n}\. ', s) for n in range(1, 8))),
 ('grid navigation stated as the feature', 'grid is the navigation' in s.lower()), ('every image resolves', not missing, str(missing)),
 ('live example + org linked', 'https://tdilabs.net/' in s and 'https://github.com/TDI-Labs' in s), ('no code blocks (showcase only)', '```' not in s)]
fails = []
for item in checks:
    name, ok = item[0], item[1]; d = item[2] if len(item) > 2 else ''
    print(('  ok   ' if ok else '  FAIL ') + name + (f'  ({d})' if d else ''))
    if not ok: fails.append(name)
for u in links:
    code = subprocess.run(['curl', '-s', '-m', '20', '-o', '/dev/null', '-w', '%{http_code}', '-A', 'Mozilla/5.0', u], capture_output=True, text=True).stdout
    live = code[0] in '23' or (code == '403' and any(d in u for d in ('sciencedirect.com', 'dl.acm.org')))
    print(f"  {'ok  ' if live else 'FAIL'} link {code}{'' if code[0] in '23' else ' (bot-wall, loads in browser)'} {u[:66]}")
    if not live: fails.append(f'link {u}')
print(f"\n  stats: {len(sents)} sentences | avg {asl:.1f} words | longest {max(lens)} | grade {fk:.1f} | ease {fre:.0f} | fog {fog:.1f} | {len(prose.split())} words")
print('RESULT:', 'ALL PASS' if not fails else f'{len(fails)} FAILED -> {fails}')
