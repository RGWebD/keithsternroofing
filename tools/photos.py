"""Convert sourced photos to web WebP. Sources: ../img (Google listing, =s2000) and ../oldsite/imgs (their Duda site)."""
from PIL import Image, ImageOps
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=os.path.join(R,'..')
MAP={
 'g15':'roofer-laying-shingles','g03':'finished-roof-gable-home','g09':'new-roof-chimney-backyard',
 'g04':'tear-off-underlayment-drip-edge','g05':'porch-roof-reframing','g06':'underlayment-shingle-bundles',
 'g07':'porch-framing-supports','g08':'old-gutters-fascia-removed','g13':'dump-truck-on-driveway',
 'g12':'stern-roofing-dump-truck','g14':'tree-limb-on-roof','g01':'office-warehouse-656-blanding',
 'g02':'warehouse-yard-pickup','g11':'blue-white-sign-656-blanding',
}
for k,n in MAP.items():
  im=ImageOps.exif_transpose(Image.open(f'{S}/img/{k}.jpg')).convert('RGB')
  if im.width>1800: im=im.resize((1800,round(im.height*1800/im.width)),Image.LANCZOS)
  im.save(f'{R}/img/{n}.webp',quality=78,method=6); print(n,im.size)
im=Image.open(f'{S}/oldsite/imgs/o34.jpg').convert('RGB'); im.save(f'{R}/img/keith-stern-portrait.webp',quality=82,method=6); print('portrait',im.size)
