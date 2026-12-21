from PIL import Image, ImageDraw, ImageFont
import os
B='episodes/01-porsche-vw/13-package/'
O=B+'thumbnail-final/'; os.makedirs(O,exist_ok=True)
F='bible/fonts/Oswald[wght].ttf'
PAR=(242,232,213); BR=(201,162,39); INK=(20,17,15)
# text box (x,y) in 1280x720 coords per concept
pos={'S1':(60,45),'S2':(60,45),'S3':(60,45)}
for n in ['S1','S2','S3']:
    im=Image.open(B+f'thumbnail-base/{n}.png').convert('RGB')
    im=im.crop((80,39,2752-80,1536-39)).resize((1280,720),Image.LANCZOS)
    d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F,135); f.set_variation_by_axes([700])
    x,y=pos[n]
    for i,(w,c) in enumerate([('MOST',PAR),('VALUABLE',BR)]):
        yy=y+i*140
        d.text((x+5,yy+5),w,font=f,fill=INK)  # hard shadow
        d.text((x,yy),w,font=f,fill=c,stroke_width=3,stroke_fill=INK)
    bb=d.textbbox((x,y+140),'VALUABLE',font=f); print(n,'text right edge',bb[2])
    im.save(O+f'{n}.png')
    im.resize((160,90),Image.LANCZOS).save(O+f'{n}_160x90.png')
    im.save(O+f'{n}_1280x720.png')
# contact sheet upscaled 160x90 view
sheet=Image.new('RGB',(3*(160*3)+40,90*3+20),(60,60,60))
for i,n in enumerate(['S1','S2','S3']):
    sheet.paste(Image.open(O+f'{n}_160x90.png').resize((480,270),Image.NEAREST),(10+i*490,10))
sheet.save(O+'phone-preview-sheet.png')
