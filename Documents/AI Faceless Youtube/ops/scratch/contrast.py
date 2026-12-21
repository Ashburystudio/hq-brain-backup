def L(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    a,b=L(a),L(b); return (max(a,b)+0.05)/(min(a,b)+0.05)
cols={'ink':'#14110F','parchment':'#F2E8D5','oxblood':'#A3262A','brass':'#C9A227','teal':'#2E6E6A','smoke':'#8A8178','ember':'#D9534A','tealhi':'#4FA39C'}
for bg in ('ink','parchment'):
    for k,v in cols.items():
        if k!=bg: print(f"{k} on {bg}: {cr(v,cols[bg]):.2f}")
