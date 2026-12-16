import cv2, numpy as np, sys
from PIL import Image
P='/home/user/hyperframes/projects/psy-night-reel/assets/'
S='/tmp/claude-0/s/663400296177/scratchpad/'
def key(i):
    im=cv2.imread(P+f'src/slide{i}.png')
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(float)
    h,s,v=hsv[...,0]*2,hsv[...,1]/255,hsv[...,2]/255
    redh=(h<22)|(h>330)
    orh=(h>=14)&(h<45)
    # red-ness score
    bgsc=np.where(redh, np.clip((s-0.35)/0.2,0,1), 0)
    sunsc=np.where(orh, np.clip((s-0.62)/0.12,0,1)*np.clip((v-0.6)/0.15,0,1),0)
    a=1-np.maximum(bgsc,sunsc)
    if i in (1,2):
        cut=np.array(Image.open(P+('cut-maya.png' if i==1 else 'cut-psilosimon.png')))[...,3]/255.
        cut=cv2.dilate((cut>0.3).astype(np.uint8),np.ones((9,9),np.uint8))
        # inpaint person hole
        im=cv2.inpaint(im,cut*255,9,cv2.INPAINT_TELEA)
        a2=cv2.inpaint((a*255).astype(np.uint8),cut*255,9,cv2.INPAINT_TELEA)/255.
        a=a2
    a=cv2.GaussianBlur(a.astype(np.float32),(3,3),0)
    rgba=np.dstack([im[...,::-1],(a*255).astype(np.uint8)])
    return rgba
for i in (1,2,3):
    r=key(i); Image.fromarray(r).save(S+f'key{i}.png')
    bg=Image.new('RGBA',(r.shape[1],r.shape[0]),(30,60,140,255)); bg.alpha_composite(Image.fromarray(r))
    bg.convert('RGB').resize((540,r.shape[0]//2)).save(S+f'keychk{i}.png')
