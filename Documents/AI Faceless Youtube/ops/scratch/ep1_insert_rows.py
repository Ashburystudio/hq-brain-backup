p = r'C:\Users\Bots\Documents\AI Faceless Youtube\episodes\01-porsche-vw\03-factsheet.md'
rows = open(r'C:\Users\Bots\Documents\AI Faceless Youtube\ops\scratch\ep1_new_rows.md', encoding='utf-8').read().rstrip('\n').split('\n')
s = open(p, encoding='utf-8').read().split('\n')
assert not any(l.startswith('| F036 |') for l in s)
i = [k for k, l in enumerate(s) if l.startswith('| F035 |')][0]
s[i + 1:i + 1] = rows
t = '\n'.join(s)
old = "options disclosed 26 Oct 2008)."
assert old in t
t = t.replace(old, old + " F036–F047 added 2026-11-24 (story bank: quote rows and scene details; no existing row changed).", 1)
open(p, 'w', encoding='utf-8').write(t)
print(sum(1 for l in t.split('\n') if l.startswith('| F0')))
