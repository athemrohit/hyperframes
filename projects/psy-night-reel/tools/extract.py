import cv2, numpy as np, json
from PIL import Image
P='/home/user/hyperframes/projects/psy-night-reel/assets/'
S='/tmp/claude-0/s/663400296177/scratchpad/'
man={}
def hsvof(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32)
    return hsv[...,0]*2,hsv[...,1]/255,hsv[...,2]/255
def save(name,rgb,a,x0,y0,x1,y1,scene):
    sub=np.dstack([rgb[y0:y1,x0:x1,::-1],(np.clip(a[y0:y1,x0:x1],0,1)*255).astype(np.uint8)])
    ys,xs=np.where(sub[...,3]>8)
    if len(ys)==0: return
    by0,by1,bx0,bx1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    sub=sub[by0:by1,bx0:bx1]
    Image.fromarray(sub).save(P+f'layers/{name}.png')
    man.setdefault(scene,{})[name]=dict(x=int(x0+bx0),y=int(y0+by0),w=int(bx1-bx0),h=int(by1-by0))
def genkey(im):
    h,s,v=hsvof(im)
    redh=(h<22)|(h>330); orh=(h>=14)&(h<45)
    bg=np.where(redh,np.clip((s-0.35)/0.2,0,1),0)
    sun=np.where(orh,np.clip((s-0.62)/0.12,0,1)*np.clip((v-0.6)/0.15,0,1),0)
    return 1-np.maximum(bg,sun)
def creammask(im,region):
    h,s,v=hsvof(im)
    m=((v>0.86)&(s<0.5)&(h>18)&(h<60)).astype(np.uint8)
    r=np.zeros_like(m); y0,y1,x0,x1=region; r[y0:y1,x0:x1]=1
    return m*r
import os; os.makedirs(P+'layers',exist_ok=True)
for si,name,treg,cutf in ((1,'maya',(270,780,110,1010),'cut-maya.png'),(2,'psilo',(270,740,20,1060),'cut-psilosimon.png')):
    im=cv2.imread(P+f'src/slide{si}.png'); H,W=im.shape[:2]
    a=genkey(im)
    cut=np.array(Image.open(P+cutf))[...,3]
    # --- title letters
    cm=creammask(im,treg)
    cm=cv2.morphologyEx(cm,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(cm,8)
    comps=[i for i in range(1,n) if st[i,4]>400 and st[i,1]<640]
    # merge small (dots) into overlapping big ones by x-range
    big=[i for i in comps if st[i,4]>2500]
    groups={i:[i] for i in big}
    for i in comps:
        if i in big: continue
        x,y,w,hh,_=st[i]; cx=x+w/2
        best=None
        for b in big:
            bx,by,bw,bh,_=st[b]
            if bx-10<=cx<=bx+bw+10 and abs((y+hh/2)-(by+bh/2))<250: best=b
        if best: groups[best].append(i)
        else: groups[i]=[i]
    order=sorted(groups,key=lambda g:(st[g,1]//120 if si==1 else 0, st[g,0]))
    allm=np.zeros(cm.shape,np.uint8)
    for k,g in enumerate(order):
        m=np.isin(lab,groups[g]).astype(np.uint8)
        allm|=m
        soft=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),np.uint8)).astype(np.float32),(5,5),0)
        soft=np.minimum(soft, np.where(cut>40,0,1)) if False else soft
        x,y,w,hh,_=st[g]
        save(f'{name}-t{k:02d}',im,soft,max(x-12,0),max(y-12,0),min(x+w+40,W),min(y+hh+40,H),name)
    # --- scape (behind person): inpaint person, remove title/header/text
    hole=cv2.dilate((cut>60).astype(np.uint8),np.ones((11,11),np.uint8))
    imI=cv2.inpaint(im,hole*255,7,cv2.INPAINT_TELEA)
    aI=cv2.inpaint((a*255).astype(np.uint8),hole*255,7,cv2.INPAINT_TELEA)/255.
    kill=np.zeros((H,W),np.uint8)
    kill[:250]=1; kill[1600:]=1
    kill|=cv2.dilate(allm,np.ones((15,15),np.uint8))
    kill[1180:1740,0:440]=1  # left text column
    kill[:, :6]=1; kill[:,W-6:]=1
    sc=aI*(1-kill)
    save(f'{name}-scape',imI,sc,0,0,W,1700,name)
    # --- front band (rows >=1560), person hole cut
    fb=a.copy(); fb[:1560]=0
    fb=fb*(1-np.clip(cut/255.*1.2,0,1))
    fb[1680:1800,30:130]=0  # little square
    fb[1560:1760,0:440]=np.where(np.arange(1560,1760)[:,None]<1740,0,fb[1560:1760,0:440])
    fb[1560:1760,880:1060]=0 # icon
    fb[:, :6]=0; fb[:,W-6:]=0
    save(f'{name}-ground',im,fb,0,1500,W,H-20,name)
    # person
    pc=np.array(Image.open(P+cutf))
    if si==2:
        r=pc[1180:1360,140:320].astype(int); k=(r[...,0]>70)&(r[...,0]>r[...,1]*1.9)&(r[...,0]>r[...,2]*1.7); pc[1180:1360,140:320][k,3]=0
    save(f'{name}-person',pc[...,[2,1,0]].copy(),pc[...,3]/255.,0,0,W,H-20,name)
    # top-right paper on psilo slide is part of scape (rows<250 killed) - keep it
    if si==2:
        tr=a.copy(); z=np.zeros_like(tr); z[140:330,840:1074]=tr[140:330,840:1074]
        save('psilo-peak',im,z,0,0,W,H,name)
# logos from slide1 via distance key
im=cv2.imread(P+'src/slide1.png').astype(np.float32)
bgc=np.median(im[120:180,500:530].reshape(-1,3),0)
d=np.linalg.norm(im-bgc,axis=2)
la=np.clip((d-40)/60,0,1)
save('logo-ignis',im.astype(np.uint8),la,240,60,500,210,'shared')
save('logo-sterling',im.astype(np.uint8),la,560,30,830,215,'shared')
# slide3 ground
im=cv2.imread(P+'src/slide3.png'); H,W=im.shape[:2]
h,s,v=hsvof(im)
redh=(h<25)|(h>320); orh=(h>=14)&(h<45)
bg=np.where(redh,np.maximum(np.clip((s-0.3)/0.2,0,1),np.clip((0.33-v)/0.1,0,1)*(s>0.25)),0)
sun=np.where(orh,np.clip((s-0.55)/0.12,0,1)*np.clip((v-0.55)/0.15,0,1),0)
a3=1-np.maximum(bg,sun); a3[:1700]=0; a3[1700:1765,190:890]=0; a3[:, :6]=0; a3[:,W-6:]=0
a3=cv2.GaussianBlur(a3.astype(np.float32),(3,3),0)
save('night-ground',im,a3,0,1650,W,H-20,'night')
json.dump(man,open(P+'layers/manifest.json','w'),indent=1)
print(json.dumps({k:{n:(v['x'],v['y'],v['w'],v['h']) for n,v in d.items()} for k,d in man.items()}))
