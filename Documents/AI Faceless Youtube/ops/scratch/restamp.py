import io,re,sys
WPM=170.0
HEADER=re.compile(r"^(##\s+B\d+\s+)\[(\d+):(\d{2})\](\s+.*)$")
def wc(s):
    return len([w for w in re.findall(r"[A-Za-z0-9\u00c0-\u00ff'\u2019%$\u20ac\u00a3.,-]+",s) if re.search(r"[A-Za-z0-9\u00c0-\u00ff]",w)])
p=sys.argv[1]
lines=io.open(p,encoding='utf-8').read().splitlines()
# first pass: collect word counts per block
idx=[];cur=None;field=None;narr={}
for i,l in enumerate(lines):
    m=HEADER.match(l.strip())
    if m:
        cur=len(idx);idx.append(i);narr[cur]="";field=None;continue
    if cur is None: continue
    f=re.match(r"^(NARRATION|VISUAL|MAP|QUOTE|SOURCES|HEADLINE):\s*(.*)$",l.strip())
    if f:
        field=f.group(1)
        if field=="NARRATION": narr[cur]=f.group(2)
        continue
    if field=="NARRATION" and l.strip() and not l.startswith("#"):
        narr[cur]+=" "+l.strip()
t=0.0
for k,i in enumerate(idx):
    m=HEADER.match(lines[i].strip())
    lines[i]="%s[%02d:%02d]%s"%(m.group(1),int(t//60),int(t%60),m.group(4))
    t+=wc(narr[k])/WPM*60
io.open(p,'w',encoding='utf-8').write("\n".join(lines)+"\n")
print("restamped %d blocks, runtime %d:%02d"%(len(idx),t//60,t%60))
