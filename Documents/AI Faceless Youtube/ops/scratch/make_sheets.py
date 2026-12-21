"""Compose G0 sheets. Clean versions (no text) are the generation references; -labelled versions are for people."""
import sys
from PIL import Image, ImageDraw, ImageFont
B='bible/characters/'; S=B+'sources/'
INK=(20,17,15); PARCH=(242,232,213); BRASS=(201,162,39)
FONT='C:/Windows/Fonts/bahnschrift.ttf'
def font(n): return ImageFont.truetype(FONT,n)
def label(im,items,size=56):
    im=im.copy(); d=ImageDraw.Draw(im); f=font(size)
    for (x,y,t) in items:
        w=d.textlength(t,font=f); pad=14
        d.rectangle([x-pad,y-pad,x+w+pad,y+size+pad],fill=INK); d.text((x,y),t,font=f,fill=PARCH)
    return im
mode=sys.argv[1]
if mode=='faces':
    im=Image.open(S+'face-grid_fix2.png').convert('RGB'); im.save(B+'face-rule-sheet.png')
    W,H=im.size; cols=[W*0.17,W*0.49,W*0.80]; rows=[H*0.04,H*0.52]
    names=[['CALM','ANGRY','SHOCKED'],['SMUG','WORRIED','LAUGHING']]
    items=[(cols[c]-60,rows[r]+20,names[r][c]) for r in range(2) for c in range(3)]
    label(im,items).save(B+'face-rule-sheet-labelled.png'); print('faces ok',im.size)
if mode=='style':
    env=sys.argv[2]
    a=Image.open(S+'style-turn_t2.png').convert('RGB'); b=Image.open(S+env).convert('RGB')
    W=a.width; gap=40
    out=Image.new('RGB',(W,a.height+b.height+gap),INK); out.paste(a,(0,0)); out.paste(b,(0,a.height+gap))
    out.save(B+'style-sheet.png')
    H=a.height
    lab=label(out,[(60,40,'FRONT'),(W*0.40,40,'THREE-QUARTER'),(W*0.74,40,'SIDE'),(60,H+gap+60,'ENVIRONMENT · STYLE I NOIR ROUND-HEADS')])
    lab.save(B+'style-sheet-labelled.png'); print('style ok',out.size)
