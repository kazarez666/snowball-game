from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math,random
out=Path(__file__).resolve().parent
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def make(w,h,cover):
 S=2;W=w*S;H=h*S;im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
 for y in range(H):
  t=y/H;d.line((0,y,W,y),fill=(int(128+98*t),int(184+57*t),int(217+34*t)))
 def poly(points,fill):d.polygon([(int(x*W),int(y*H)) for x,y in points],fill=fill)
 poly([(0,.37),(.35,.13),(.67,.35),(1,.09),(1,.67),(0,.67)],'#b6ddeb');poly([(0,.50),(.24,.35),(.53,.47),(.78,.30),(1,.43),(1,1),(0,1)],'#eff8fc');poly([(0,.75),(.5,.55),(1,.68),(1,1),(0,1)],'#cfE5ef')
 def tree(x,y,s):
  X=x*W;Y=y*H;R=s*H;d.ellipse((X-R*.36,Y-R*.10,X+R*.36,Y+R*.13),fill='#b0cfdf');d.rectangle((X-R*.05,Y-R*.35,X+R*.05,Y),fill='#8b6c55')
  for i in range(3):
   z=Y-R*(.20+i*.22);a=R*(.35-i*.065);d.polygon([(X-a,z),(X,z-R*.48),(X+a,z)],fill='#438b85');d.polygon([(X-a*.64,z-R*.11),(X,z-R*.48),(X+a*.64,z-R*.11)],fill='#e3f5fa')
 for x,y,s in [(.10,.65,.28),(.88,.67,.27),(.76,.48,.17),(.25,.46,.17),(.97,.43,.16)]:tree(x,y,s)
 # house and car match shapes of game models
 x=.80*W;y=.70*H;u=.16*H;d.rectangle((x-u*.6,y-u*.8,x+u*.6,y),fill='#d28c75');d.polygon([(x-u*.8,y-u*.8),(x,y-u*1.33),(x+u*.8,y-u*.8)],fill='#55738b');d.polygon([(x-u*.64,y-u*.94),(x,y-u*1.33),(x+u*.64,y-u*.94)],fill='#f1f9fd');d.rectangle((x-u*.42,y-u*.63,x-u*.15,y-u*.38),fill='#426988');d.rectangle((x+u*.15,y-u*.63,x+u*.42,y-u*.38),fill='#426988');d.rectangle((x-u*.12,y-u*.40,x+u*.12,y),fill='#55738b')
 x=.18*W;y=.79*H;u=.15*H;d.rounded_rectangle((x-u*.75,y-u*.43,x+u*.75,y+u*.13),radius=int(u*.12),fill='#df6b59');d.polygon([(x-u*.47,y-u*.43),(x-u*.25,y-u*.73),(x+u*.25,y-u*.73),(x+u*.47,y-u*.43)],fill='#527b9a');d.line((x,y-u*.72,x,y-u*.43),fill='#e8f5fb',width=int(u*.06));
 for xx in [x-u*.42,x+u*.42]:d.ellipse((xx-u*.16,y-u*.02,xx+u*.16,y+u*.30),fill='#263e50')
 # snowball, gradient rendered per pixel within its circle
 cx=int(W*(.58 if cover else .51));cy=int(H*(.57 if cover else .48));r=int(H*(.285 if cover else .31));d.ellipse((cx-r,cy+r*.64,cx+r,cy+r*1.23),fill='#91b6cd');px=im.load()
 for yy in range(max(0,cy-r),min(H,cy+r+1)):
  for xx in range(max(0,cx-r),min(W,cx+r+1)):
   nx=(xx-cx)/r;ny=(yy-cy)/r;q=nx*nx+ny*ny
   if q<=1:
    nz=math.sqrt(1-q);l=max(0,-nx*.4-ny*.5+nz*.7);px[xx,yy]=(int(177+75*l),int(209+42*l),int(226+28*l))
 random.seed(42)
 for i in range(110):
  a=random.random()*math.tau;u=math.sqrt(random.random())*.92;x=cx+math.cos(a)*u*r;y=cy+math.sin(a)*u*r;z=random.uniform(.007,.019)*r;d.ellipse((x-z,y-z,x+z,y+z),fill='#dceef8')
 for i in range(32):
  a=random.random()*math.tau;u=random.uniform(1.03,1.35);x=cx+math.cos(a)*u*r;y=cy+math.sin(a)*u*r;z=random.uniform(.012,.055)*r;d.ellipse((x-z,y-z,x+z,y+z),fill='#f8fdff')
 if cover:
  f=ImageFont.truetype(font,int(H*.102));f2=ImageFont.truetype(font,int(H*.061));d.text((W*.045,H*.06),'СНЕЖНЫЙ КОМ',font=f,fill='#ffffff',stroke_width=4*S,stroke_fill='#28658c');d.text((W*.05,H*.195),'СНЕСИ ВСЁ!',font=f2,fill='#ffdb77',stroke_width=3*S,stroke_fill='#985a2d')
 im.resize((w,h),Image.Resampling.LANCZOS).save(out/('cover-ru.png' if cover else 'icon.png'))
make(512,512,False);make(800,470,True)
