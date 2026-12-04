import numpy as np
from PIL import Image, ImageDraw, ImageFont
R='/home/user/rustic/stripped-golf'; OUT=R+'/social/post-01'
W,H=2160,2700
MED='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def grade(im, cool=0.0):
    a=np.asarray(im.convert('RGB')).astype(np.float32)/255
    l=(a@np.array([.299,.587,.114]))[...,None]
    a=l+(a-l)*(0.88-cool*0.08)                       # soften saturation
    a[...,2]*=1+cool*0.06; a[...,0]*=1-cool*0.04      # pull orange back
    s=a*a*(3-2*a); a=0.8*a+0.2*s                      # gentle S
    a=0.05+a*(0.955-0.05)                             # matte blacks, creamy whites
    a[...,0]*=1.015; a[...,2]*=0.975                  # light warm cast
    a+=np.random.default_rng(3).normal(0,0.010,a.shape[:2])[...,None]
    return Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
def fit(n,cool=0.0):
    im=Image.open(n+'.jpg'); im=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS)
    y=(im.height-H)//2; return grade(im.crop((0,y,W,y+H)),cool)
def logo(name,w):
    m=Image.open(f'{R}/logo-system/{name}.png').convert('RGBA'); m=m.crop(m.getbbox())
    return m.resize((w,int(m.height*w/m.width)),Image.LANCZOS)
def paste(im,m,x,y): im.paste(m,(x,y),m)

# 1 cover: stacked logo top centre
s1=fit('e2'); m=logo('stripped-primary-stacked-white',280); paste(s1,m,700,110)
# 2 portrait: small logomark bottom right
s2=fit('g2'); m=logo('stripped-logomark-white',96); paste(s2,m,W-96-110,H-m.height-120)
# 3 back view: editorial text block, left middle
s3=fit('f2'); d=ImageDraw.Draw(s3); f=ImageFont.truetype(MED,30); fl=ImageFont.truetype(MED,30)
y=1380
for t in ['STRIPPED [GOLF]','','A COLLECTION ROOTED IN','THE GAME, THE LIGHT','AND THE PEOPLE OF NAIROBI.','','DROP 01  [2027]']:
    d.text((120,y),t,font=f,fill=(246,242,234)); y+=44
d.text((120,H-160),'COLLECTION [001]',font=fl,fill=(246,242,234))
# 4 cart: wordmark centred low
s4=fit('b2',cool=1.0); m=logo('stripped-wordmark-white',760); paste(s4,m,(W-m.width)//2,int(H*0.86))
for i,s in enumerate([s1,s2,s3,s4],1):
    s.save(f'{OUT}/0{i}.jpg',quality=95)
    s.resize((1080,1350),Image.LANCZOS).save(f'{OUT}/0{i}-instagram.jpg',quality=95)
c=Image.new('RGB',(1600,500))
for i,s in enumerate([s1,s2,s3,s4]): c.paste(s.resize((400,500)),(i*400,0))
c.save('sheet.png')
