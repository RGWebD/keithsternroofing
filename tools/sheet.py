from PIL import Image, ImageDraw, ImageFont
import cairosvg, io, os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));B=R+'/brand'
W,H=1800,1250;sh=Image.new('RGB',(W,H),'#f4f6fa');d=ImageDraw.Draw(sh)
F=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
d.text((60,40),'Keith Stern Roofing · logo clean-up (their real logo, traced, not redrawn)',font=F(34),fill='#0c2147')
d.text((60,90),'Source: 300×133 white PNG from keithsternroofing.com. Roofline + lettering traced to vector; the tiny license line re-set in DejaVu Sans Bold to match.',font=F(20,False),fill='#5b6474')
def svgimg(n,w): return Image.open(io.BytesIO(cairosvg.svg2png(url=f'{B}/{n}.svg',output_width=w))).convert('RGBA')
# original vs clean on navy
for i,(lab,im) in enumerate([('Original (300 px, upscaled)',Image.open(B+'/_source-logo-site.png').convert('RGBA').resize((600,266),Image.NEAREST)),('Cleaned vector',svgimg('logo-white',600))]):
  x=60+i*860;d.rectangle((x,150,x+800,560),fill='#0c2147');im.thumbnail((640,360));sh.paste(im,(x+(800-im.width)//2,150+(410-im.height)//2),im);d.text((x,575),lab,font=F(20),fill='#0c2147')
# versions
y=640
for i,(n,bg) in enumerate([('logo-navy','#ffffff'),('logo-blue','#ffffff'),('logo-white','#1b4fb0'),('logo-white-nolic','#0c2147')]):
  x=60+i*430;d.rectangle((x,y,x+400,y+250),fill=bg,outline='#d6dce8');im=svgimg(n,330);im.thumbnail((330,200));sh.paste(im,(x+(400-im.width)//2,y+(250-im.height)//2),im);d.text((x,y+260),n+'.svg',font=F(17,False),fill='#5b6474')
# favicons + palette
y=960
for i,s in enumerate([16,32,48,180]):
  im=Image.open(f'{B}/favicon-{s}.png').convert('RGBA');x=60+sum([16,32,48,180][:i])+i*30;sh.paste(im,(x,y+(180-s)),im)
d.text((60,y+200),'Favicons (derived: roofline from the logo + KS initials)',font=F(17,False),fill='#5b6474')
for i,(hx,n) in enumerate([('#0c2147','Navy'),('#1b4fb0','Sign blue'),('#dfe9fb','Sky'),('#2a2e35','Shingle'),('#f39a1e','Truck orange'),('#f4f6fa','Paper')]):
  x=700+i*180;d.rectangle((x,y,x+150,y+150),fill=hx,outline='#d6dce8');d.text((x,y+160),n,font=F(18),fill='#0c2147');d.text((x,y+186),hx,font=F(16,False),fill='#5b6474')
d.text((700,y+225),'Type: Zilla Slab (display) · Barlow / Barlow Condensed (body, labels)',font=F(18,False),fill='#0c2147')
sh.save('/workspace/lead8/brand-sheet.png');sh.save(B+'/_brand-sheet.png')
