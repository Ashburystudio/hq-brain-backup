import json, math, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,FPS,N=1920,1080,30,420
S=2  # supersample for map
D="bible/style-test/lock-test/I/"
OUT=D+"sfx-reel.mp4"
F=lambda n,s: ImageFont.truetype("C:/Windows/Fonts/"+n,s)
CREAM=(226,212,176); INK=(14,13,12); RED=(196,52,40); GOLD=(214,168,74)
# plates
bg=Image.open(D+"shot-3-2k.png").convert("RGB")
bg=bg.resize((W*2,H*2),Image.LANCZOS)
bg=ImageChops.multiply(bg,Image.new("RGB",bg.size,(215,215,215)))
ex=Image.open(D+"exec-cutout-2k.png").convert("RGBA")
eh=int(H*2*0.75); ew=int(ex.width*eh/ex.height)
ex=ex.resize((ew,eh),Image.LANCZOS)
# vignette
vig=Image.new("L",(W,H),0); d=ImageDraw.Draw(vig)
for i in range(60):
    v=int(255*(i/60)**1.6); d.ellipse([-W*0.35+i*8,-H*0.35+i*4.5,W*1.35-i*8,H*1.35-i*4.5],fill=v)
vig=vig.filter(ImageFilter.GaussianBlur(40))
noise=Image.effect_noise((W,H),18).convert("RGB")
def finish(im):
    im=im.convert("RGB")
    im=Image.composite(im,Image.new("RGB",(W,H),(0,0,0)),vig.point(lambda v:int(90+v*0.65)))
    return im
# map nodes (1x coords)
NODES={"A":(300,700,"FOUNDER"),"B":(960,380,"HOLDCO"),"C":(1620,700,"BANK"),"D":(960,900,"TRUST")}
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def map_frame(f):
    im=Image.new("RGB",(W*S,H*S),(18,17,15))
    # paper grain
    g=noise.resize((W*S,H*S)); im=ImageChops.blend(im,g,0.05)
    d=ImageDraw.Draw(im)
    # grid lines faint
    for x in range(0,W,120): d.line([x*S,0,x*S,H*S],fill=(30,29,26),width=2)
    for y in range(0,H,120): d.line([0,y*S,W*S,y*S],fill=(30,29,26),width=2)
    # dim static edges
    for a,b in (("A","B"),("B","C")):
        ax,ay,_=NODES[a]; bx,by,_=NODES[b]
        d.line([ax*S,ay*S,bx*S,by*S],fill=(92,84,66),width=4*S)
    # ownership line draw 30..45
    x_=max(0,min(1,(f-29)/14)); p=1-(1-x_)**2
    if f>=30:
        ax,ay=NODES["A"][:2]; cx,cy=NODES["C"][:2]
        x=ax+(cx-ax)*p
        d.line([ax*S,ay*S,x*S,ay*S],fill=RED,width=10*S)
        if p>0:
            d.polygon([(x*S,ay*S-18*S),(x*S+30*S,ay*S),(x*S,ay*S+18*S)],fill=RED)
        if p>=1:
            d.text((960*S,(ay-40)*S),"51%",font=F("georgiab.ttf",44*S),fill=CREAM,anchor="mm")
    # nodes
    def node(k,sc=1.0):
        x,y,l=NODES[k]; r=int(62*sc)
        d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=INK,outline=CREAM,width=6*S)
        if sc>0.6: d.text((x*S,(y+r+34)*S),l,font=F("georgiab.ttf",int(34*S*min(1,sc))),fill=CREAM,anchor="mm")
    for k in "ABC": node(k)
    # pop node D at frame 90, 6-frame overshoot
    if f>=90:
        t=(f-89)/6
        sc=1.0 if t>=1 else 1.25*math.sin(min(1,t)*math.pi/2)*(1-0.2*t) 
        sc=min(sc,1.2) if t<1 else 1.0
        node("D",sc if sc>0 else 0.01)
        if t<1:
            rr=int(62*(1+t*1.2)); d.ellipse([(960-rr)*S,(900-rr)*S,(960+rr)*S,(900+rr)*S],outline=GOLD,width=4*S)
    # counter
    yr=1927+(f>=135)+(f>=144)+(f>=153)
    flash=any(0<=f-s<3 for s in (135,144,153))
    d.text((960*S,110*S),str(yr),font=F("georgiab.ttf",110*S),fill=(GOLD if flash else CREAM),anchor="mm")
    d.text((960*S,190*S),"YEAR",font=F("georgia.ttf",30*S),fill=(150,140,112),anchor="mm")
    if 135<=f<165 and flash: pass
    return im
def zoomed(im,z):
    cw,ch=W*S/z,H*S/z; cx,cy=960*S,(540+20*(z-1)/0.75)*S
    box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)
    return im.resize((W,H),Image.LANCZOS,box=box)
def scene3(f):
    t=(f-285)/(N-285)
    z=1.12+0.05*t
    cw,ch=W*2/z,H*2/z
    box=((W*2-cw)/2,(H*2-ch)/2,(W*2+cw)/2,(H*2+ch)/2)
    im=bg.resize((W,H),Image.LANCZOS,box=box).convert("RGBA")
    e=ex.resize((int(ew*z/2),int(eh*z/2)),Image.LANCZOS)
    im.alpha_composite(e,(int(W*0.68-e.width/2+ (1-z)*0),H-e.height+int(10*z)))
    return im.convert("RGB")
def card(base,text,sub,f0,f,cy,fade=None):
    t=(f-f0)/4
    sc=1.0 if t>=1 else 1.08-0.08*ease(t)
    a=1.0
    if fade and f>=fade[0]: a=max(0,1-(f-fade[0])/(fade[1]-fade[0]))
    if a<=0: return base
    cw,ch=1000,300
    c=Image.new("RGBA",(cw,ch),CREAM+(255,)); d=ImageDraw.Draw(c)
    d.rectangle([8,8,cw-9,ch-9],outline=INK,width=6)
    d.text((cw/2,ch*0.46),text,font=F("georgiab.ttf",104),fill=INK,anchor="mm")
    d.text((cw/2,ch*0.84),sub,font=F("georgia.ttf",34),fill=(90,40,30),anchor="mm")
    c=c.resize((int(cw*sc),int(ch*sc)),Image.LANCZOS)
    if a<1: c.putalpha(c.getchannel("A").point(lambda v:int(v*a)))
    base=base.convert("RGBA"); base.alpha_composite(c,(int(W*0.32-c.width/2),int(cy-c.height/2)))
    return base.convert("RGB")
def title(base,f0,f):
    t=(f-f0)/4; sc=1.0 if t>=1 else 1.15-0.15*ease(t)
    ov=Image.new("RGBA",(W,H),(0,0,0,190))
    base=base.convert("RGBA"); base.alpha_composite(ov)
    l=Image.new("RGBA",(1500,420),(0,0,0,0)); d=ImageDraw.Draw(l)
    d.text((750,170),"THE POWER MAP",font=F("georgiab.ttf",125),fill=CREAM,anchor="mm")
    d.line([300,290,1200,290],fill=RED,width=8)
    d.text((750,350),"HOW POWER IS BUILT AND LOST",font=F("georgia.ttf",48),fill=GOLD,anchor="mm")
    l=l.resize((int(1500*sc),int(420*sc)),Image.LANCZOS)
    base.alpha_composite(l,(int(W/2-l.width/2),int(H/2-l.height/2)))
    return base.convert("RGB")
EV=[]
def frame(f):
    if f<285:
        m=map_frame(f)
        z=1.0
        if f>=210: z=1+0.75*((f-210)/75)**2.2   # riser build 210..285, peak on cut
        im=zoomed(m,z)
        im=finish(im)
        return im
    im=finish(scene3(f))
    im=card(im,"$2.4 BILLION","TEST CARD - NOT A FACT",285,f,H*0.36,fade=(330,342))
    if f>=375: im=title(im,375,f)
    return im
if __name__=="__main__":
    only=[int(x) for x in sys.argv[1:]]
    if only:
        os.makedirs("ops/scratch/sfxreel",exist_ok=True)
        for f in only: frame(f).save(f"ops/scratch/sfxreel/f{f:03d}.png")
        sys.exit()
    p=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-preset","medium","-r","30","-an","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait(); print("exit",p.returncode)
