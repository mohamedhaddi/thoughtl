#!/usr/bin/env python3
# Usage: python3 _build/footer-plates.py OUT_DIR  (reads the Gemini originals from thoughtl-site-research/footer-generated/)
# Footer plates made to sit in the page's own tone. Day plates are multiplied onto the cloth, so their paper or
# sky is divided out to white (white disappears under multiply). Night plates are screened onto the cloth, so
# their sky is taken down to black (black disappears under screen) and the rest stretched to keep the highlights.
# The sky tone is the median of the picture's top 30%.
import numpy as np, sys
from PIL import Image
SRC='/mnt/project-files/thoughtl-site-research/footer-generated/'; OUT=sys.argv[1]
for scene in ['dunes','coast','rider','atlas','oasis']:
    for t in ['day','night']:
        a=np.asarray(Image.open(f'{SRC}{scene}-{t}.png').convert('RGB')).astype(float)
        sky=np.median(a[:int(a.shape[0]*.3)].reshape(-1,3),axis=0)
        if t=='day': b=a*255/sky
        else: b=(a-sky)/(255-sky)*255
        im=Image.fromarray(np.clip(b,0,255).round().astype(np.uint8))
        for w in (2560,1280):
            r=im if w==2560 else im.resize((1280,548),Image.LANCZOS)
            r.save(f'{OUT}/foot-{scene}-{t}-{w}.webp',quality=84,method=6); r.save(f'{OUT}/foot-{scene}-{t}-{w}.avif',quality=62)
        print(scene,t,'sky',sky.round())
