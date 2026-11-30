"""Their real logo (white-on-transparent PNG, 300x133 from keithsternroofing.com) traced to vector, not redrawn."""
import os, re, numpy as np, vtracer, cairosvg
from PIL import Image, ImageFilter
from scipy import ndimage
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=f'{R}/brand'
src=Image.open(f'{B}/_source-logo-site.png').convert('RGBA')
a=np.asarray(src).astype(float)
lum=(a[...,0]*.3+a[...,1]*.55+a[...,2]*.15)/255
m=(a[...,3]/255)*np.clip((lum-0.25)/0.6,0,1)   # whiteness inside the alpha
S=6
mi=Image.fromarray((m*255).astype('uint8')).resize((src.width*S,src.height*S),Image.BICUBIC).filter(ImageFilter.GaussianBlur(S*0.55))
mb=(np.asarray(mi)>140)
# trim
ys,xs=np.where(mb); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); pad=6
mb=mb[y0-pad:y1+pad,x0-pad:x1+pad]
H,W=mb.shape
# split off the small license line (rebuilt as glyph paths below; the 300px source is too small to trace it cleanly)
lab0,n0=ndimage.label(mb); objs=ndimage.find_objects(lab0)
occ=mb.any(axis=1); y=H-1
while not occ[y]: y-=1
while occ[y]: y-=1          # top of license line
ry=y
lic=[i for i in range(n0) if objs[i][0].start>ry]
LX0=min(objs[i][1].start for i in lic); LX1=max(objs[i][1].stop for i in lic)
LY0=min(objs[i][0].start for i in lic); LY1=max(objs[i][0].stop for i in lic)
print('license band',ry,LX0,LX1,LY0,LY1,len(lic))
for i in lic: mb[lab0==i+1]=False
Image.fromarray(np.where(mb,0,255).astype('uint8')).save('/tmp/ks_mask.png')
vtracer.convert_image_to_svg_py('/tmp/ks_mask.png','/tmp/ks.svg',colormode='binary',filter_speckle=8,corner_threshold=60,length_threshold=4,splice_threshold=45,path_precision=1)
svg=open('/tmp/ks.svg').read()
paths=re.findall(r'<path[^>]*d="([^"]+)"[^>]*transform="translate\(([-\d.]+),([-\d.]+)\)"',svg)
if not paths: paths=[(d,'0','0') for d in re.findall(r'<path[^>]*d="([^"]+)"',svg)]
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
def textpath(txt,font,x0,x1,ybase,capH):
  f=TTFont(font); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
  cap=getattr(f['OS/2'],'sCapHeight',0) or 1493; sc=capH/cap
  adv=[gs[cmap[ord(c)]].width for c in txt]; natural=sum(adv)*sc
  last=gs[cmap[ord(txt[-1])]]; 
  track=((x1-x0)-natural)/(len(txt)-1)
  out='';x=x0
  for c,a in zip(txt,adv):
    pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,x,ybase)); gs[cmap[ord(c)]].draw(tp); out+=f'<path d="{pen.getCommands()}"/>'
    x+=a*sc+track
  return out
LIC=textpath('LIC. # CCC1325623','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',LX0,LX1,LY1,LY1-LY0)
def mk(fill,bg=None,full=True):
  body=''.join(f'<path d="{d}" transform="translate({tx},{ty})"/>' for d,tx,ty in paths)
  h=H if full else H
  rect=f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ''
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Keith Stern Roofing logo">{rect}<g fill="{fill}" fill-rule="evenodd">{body}</g>{('<g fill="'+fill+'" fill-rule="nonzero">'+LIC+'</g>') if full else ''}</svg>'
open(f'{B}/dims.txt','w').write(f'{W} {H}\n')
for name,fill,full in [('white','#ffffff',True),('navy','#0c2147',True),('blue','#1b4fb0',True),('white-nolic','#ffffff',False),('navy-nolic','#0c2147',False)]:
  s=mk(fill,full=full)
  if not full: s=s.replace(f'viewBox="0 0 {W} {H}"',f'viewBox="0 0 {W} {ry+4}"')
  open(f'{B}/logo-{name}.svg','w').write(s)
  cairosvg.svg2png(bytestring=s.encode(),write_to=f'{B}/logo-{name}.png',output_width=1200)
  Image.open(f'{B}/logo-{name}.png').save(f'{B}/logo-{name}.webp',quality=90,method=6)
print(W,H,len(paths),os.path.getsize(f'{B}/logo-white.svg'))
# favicon: roofline component only (largest component touching top) on sign-blue rounded square
lab,n=ndimage.label(mb); sizes=ndimage.sum(mb,lab,range(1,n+1))
tops=[(ndimage.find_objects(lab)[i][0].start,i+1,sizes[i]) for i in range(n)]
roof=min(tops)[1]
rm=(lab==roof); ys,xs=np.where(rm); rm=rm[ys.min():ys.max()+1,xs.min():xs.max()+1]
ri=Image.fromarray((rm*255).astype('uint8'))
def fav(sz):
  im=Image.new('RGBA',(512,512),(0,0,0,0)); from PIL import ImageDraw
  d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,511,511),radius=96,fill=(27,79,176,255))
  r=ri.resize((440,round(440*ri.height/ri.width)),Image.LANCZOS)
  # thicken for small sizes
  if sz<=48: r=r.filter(ImageFilter.MaxFilter(9))
  white=Image.new('RGBA',r.size,(255,255,255,255)); white.putalpha(r)
  im.alpha_composite(white,(36,70))
  # 'KS' initials under the roof, set from DejaVu Serif Bold (stand-in; derived favicon)
  from PIL import ImageFont
  f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',230)
  d.text((256,330),'KS',font=f,fill='white',anchor='mm')
  return im.resize((sz,sz),Image.LANCZOS)
for s in (16,32,48,180,192,512): fav(s).save(f'{B}/favicon-{s}.png')
fav(48).save(f'{B}/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
