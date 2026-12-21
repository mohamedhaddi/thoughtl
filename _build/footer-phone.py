#!/usr/bin/env python3
# Usage: python3 _build/footer-phone.py OUT_DIR
# Phone plates for the dunes footer (his ask, Dec 21): a portrait crop of the same plate, centred on the caravan
# (its figures run from x 1229 to 1375 in the 2560-wide original) and taken from the bottom, so on a phone the
# picture is larger and still sharp. The crop is 640x1005, the stage's own proportions on a phone (100vw by 157vw,
# site.css), so nothing is cropped again in the browser. The 1280 version is doubled with FSRCNN for 3x screens.
# Needs opencv-contrib-python-headless and the FSRCNN_x2.pb model (github.com/Saafke/FSRCNN_Tensorflow).
import numpy as np, sys, cv2
from PIL import Image
SRC='/mnt/project-files/thoughtl-site-research/footer-generated/'; OUT=sys.argv[1]
MODEL=sys.argv[2] if len(sys.argv)>2 else '/tmp/sr/FSRCNN_x2.pb'
CX,W,H=1302,640,1005
sr=cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(MODEL); sr.setModel('fsrcnn',2)
for t in ['day','night']:
    a=np.asarray(Image.open(f'{SRC}dunes-{t}.png').convert('RGB')).astype(float)
    sky=np.median(a[:int(a.shape[0]*.3)].reshape(-1,3),axis=0)          # as footer-plates.py
    b=a*255/sky if t=='day' else (a-sky)/(255-sky)*255
    crop=np.ascontiguousarray(np.clip(b,0,255).round().astype(np.uint8)[a.shape[0]-H:, CX-W//2:CX+W//2])
    up=cv2.cvtColor(sr.upsample(cv2.cvtColor(crop,cv2.COLOR_RGB2BGR)),cv2.COLOR_BGR2RGB)
    for w,im in ((1280,up),(640,crop)):
        im=Image.fromarray(im); im.save(f'{OUT}/foot-dunes-{t}-phone-{w}.webp',quality=84,method=6); im.save(f'{OUT}/foot-dunes-{t}-phone-{w}.avif',quality=62)
