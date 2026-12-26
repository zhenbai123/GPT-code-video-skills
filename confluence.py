"""水 / 火 / 风合流镜头。背景只读取两张空镜，前景按二拍和三拍重新绘制。"""
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# 绝对帧, 水球中心和半径, 高光位置, 火种中心和焰长
KEYS = [
(271,86,62,42,36,-23,-7,0,0,0),
(273,265,144,35,40,2,-24,1812,26,80),
(275,470,249,38,37,-21,-13,1733,199,85),
(277,587,325,36,37,-10,-23,1664,285,53),
(279,721,403,37,35,-10,-22,1591,389,50),
(281,848,470,36,38,-9,-22,1529,490,39),
(283,969,540,40,35,2,2,1496,583,56),
(285,1067,597,39,37,2,5,1472,621,39),
(287,1139,658,40,35,-17,-19,1450,658,46),
(289,1183,679,39,36,-9,-18,1448,680,44),
(291,1208,691,40,36,4,-22,1436,695,30),
(293,1225,701,41,37,6,-21,1427,701,32),
(295,1237,704,40,37,8,-19,1418,705,28),
(296,1249,709,40,38,9,-20,1416,706,27),
(297,1249,710,40,38,9,-20,1413,709,31),
(299,1256,706,40,40,15,-17,1407,704,32),
(301,1256,706,40,40,15,-17,1406,701,33),
(302,1264,705,37,40,19,-15,1406,701,31),
(303,1264,705,37,40,19,-15,1406,699,25)]

# 风带中心线：横坐标，纵坐标，带宽
WIND = {
282:[(-10,253,12),(47,277,9),(110,289,6),(172,276,4),(201,257,4),(220,232,0)],
284:[(-10,253,15),(65,228,8),(123,244,2),(169,273,7),(221,323,3),(257,339,6),(284,314,4),(271,294,0)],
286:[(-10,362,19),(70,397,7),(138,401,7),(202,378,5),(248,337,3),(271,281,0)],
288:[(-10,299,22),(65,318,14),(144,354,9),(228,384,6),(299,388,4),(333,365,0)],
290:[(-10,324,19),(88,317,14),(157,323,6),(260,355,7),(318,358,4),(353,347,0)],
292:[(-10,334,9),(60,335,13),(161,334,21),(261,331,12),(329,337,6),(378,352,0)],
294:[(-10,344,11),(82,350,16),(161,334,20),(250,312,11),(317,318,5),(365,339,4),(392,373,0)],
296:[(-10,367,13),(53,377,14),(140,358,20),(230,334,14),(301,329,6),(377,342,4),(411,343,0)],
299:[(-10,373,8),(85,380,9),(172,371,13),(273,350,8),(365,342,5),(434,355,0)],
302:[(-10,382,10),(85,385,9),(193,373,8),(284,361,4),(351,357,2),(448,364,0)]}

def sat(z):
    return np.clip(z,0,1)

def tint(img,c,a):
    return img+(np.asarray(c,dtype='f')-img)*sat(a)[...,None]

def light(img,c,a):
    return img + (255-img)*(np.asarray(c,dtype='f')/255)*sat(a)[...,None]

def patch(im,cx,cy,r):
    u,v=max(0,cx-r),max(0,cy-r)
    roi=im[v:cy+r,u:cx+r]
    y,x=np.mgrid[v:v+roi.shape[0],u:u+roi.shape[1]].astype('f')
    return roi,x-cx,y-cy

def orb(im,k):
    n,cx,cy,rx,ry,hx,hy,*_=k
    roi,x,y=patch(im,cx,cy,95)
    a=np.arctan2(y,x)
    r=np.hypot(x/rx,y/ry)+.026*np.sin(3*a+n*.43)+.012*np.sin(5*a-n*.27)
    surface=sat((1.015-r)*16)
    base=roi.astype('f')
    g=np.exp(-r*r*.57)
    img=light(base,(34,163,255),.14*g)
    # 含水折射体、边缘全反射、弧形天光、移动焦散
    col=tint(base,[27,91,159],.44)+np.array([8,37,39])*np.exp(-((x-10)**2+(y-7)**2)/422)[...,None]
    col=light(col,(52,210,255),r**5*.71)
    caustic=sat((y/ry-.50-.12*np.cos(6*a+n*.24))*16)*sat((-x/rx+.27)*5)
    col=tint(col,[55,191,240],caustic*(.31+.28*np.cos(.34*n)))
    img=tint(img,col,surface)
    img=tint(img,[164,246,255],.97*np.exp(-((r-.968)*20)**2))
    q=np.arctan2(hy,hx)
    u=(x-hx)*np.cos(q)+(y-hy)*np.sin(q)
    v=(x-hx)*np.sin(q)-(y-hy)*np.cos(q)
    hl=(u/9)**2+(v/14)**2
    peak=0.25 if n in (271,283,285) else .99
    img=light(img,[158,232,255],np.exp(-hl*.36)*peak*.79)
    img=tint(img,[239,255,255],sat((1.1-hl)*2)*peak)
    # 小反光
    dx=x+hx*.91+9
    dy=y+hy*.9-7
    img=light(img,[148,240,255],.56*np.exp(-(dx*dx+dy*dy)/11))
    img=light(img,[168,245,255],.29*np.exp(-((r-.982)*10)**2))
    roi[:]=np.clip(img,0,255)

def flame(im,k):
    n,cx,cy,L=k[0],*k[-3:]
    if L<=0:return
    roi,x,y=patch(im,cx,cy,198)
    # 两支分叉，速度下降时火焰收短
    drift=np.interp(n,[273,279,289,295,303],[.57,.47,.31,.13,.06])
    h=-y/L
    px=x+y*drift-4*np.sin(h*7+n*1.6)*sat(h*3)
    lw=13+sat((L-40)/30)*3
    body=np.hypot(px/lw,y/16)
    lobe=1-np.abs(px)/(lw*1.07)-h*.93+.10*np.cos(y*.37+n*.9)
    split=1-np.abs(px-11*np.sin(n)*np.sin(h*2.8)-5)/(lw*.77)-h*1.7
    f=np.maximum(1-body,np.maximum(lobe,split)-np.maximum(y,0)*.135)
    glow=np.exp(-.5*((x+y*drift)**2/23**2+(y+L*.29)**2/(L*.63)**2))
    img=roi.astype('f')+glow[...,None]*[78,25,8]
    img=light(img,[241,64,0],.76*np.exp(-np.maximum(0,-f)*2.05))
    img=tint(img,[255,70,14],sat(3.5*f+.39))
    img=tint(img,[255,127,22],sat(f*1.3-.18))
    core=np.hypot((px+2+1.4*np.sin(y*.33+n))/6,(y-1)/10)
    img=tint(img,[255,231,103],sat(2*(1.12-core)))
    img=light(img,[255,143,54],.4*np.exp(-core**2*.32))
    roi[:]=np.clip(img,0,255)
    # 火星以每两帧一张的节奏脱离并暗下去
    for j in range(13):
        age=((n-273)*.071+j*.381966)%1
        reach=age*(93+90*sat((298-n)/18))
        ox=int(cx+reach*(drift+.55*np.cos(j*51.23)))
        oy=int(cy-reach-L*.4)
        if not (0<ox<1920 and oy>0):continue
        pix,xx,yy=patch(im,ox,oy,21)
        d=(xx+yy*(.15+.3*np.cos(j)))**2 + yy**2*.53
        w=(1-age)*(.63+.28*np.sin(j*33))*sat(.44+L*.007)
        amt=(np.exp(-d/54)*.31+np.exp(-d/(3+7*w)))*w
        pix[:]=np.clip(pix+amt[...,None]*[254,88,9],0,255)

def breeze(im,n):
    if n<282:return
    k=max(i for i in WIND if i<=n)
    p=np.array(WIND[k],float)
    p=np.concatenate((p[:1],p,p[-1:]))
    t=np.linspace(0,1,22,endpoint=False)[:,None]
    path=np.concatenate([b+.5*t*((c-a)+t*(2*a-5*b+4*c-d+t*(-a+3*b-3*c+d))) for a,b,c,d in zip(p,p[1:],p[2:],p[3:])])
    points=path[:,:2]
    norm=np.gradient(points,axis=0)[:,::-1]*[-1,1]
    norm=norm/np.linalg.norm(norm,axis=1)[:,None]
    delta=norm*path[:,2:]*.58
    top,bot=points+delta,points-delta
    S=3
    layer=Image.new('RGBA',(490*S,250*S))
    ctx=ImageDraw.Draw(layer)
    def coords(xy):return [tuple(pt) for pt in np.rint((xy-[0,181])*S).astype(int).tolist()]
    outline=coords(np.concatenate((top,bot[::-1],top[:1])))
    ctx.polygon(outline,fill=(203,232,152,255))
    ctx.line(outline,fill=(15,33,34,245),width=2*S,joint='curve')
    m=len(points)//3
    ctx.polygon(coords(np.concatenate((bot[:m]+norm[:m]*1.6,points[:m][::-1]))), fill=(241,253,182,253))
    ctx.line(coords(points[m:m+17]),fill=(93,137,78,186),width=S)
    layer=layer.resize((490,250),Image.Resampling.LANCZOS)
    lum=np.asarray(layer.getchannel('A').filter(ImageFilter.GaussianBlur(9)),dtype='f')/255
    region=im[181:431,:490]
    arr=np.asarray(layer,dtype='f')
    region[:]=tint(light(region.astype('f'),[142,237,89],lum*.23),arr[:,:,:3],arr[:,:,3]/255)

class Confluence:
    def __init__(self,source):
        # 跳过整秒的 264 帧，再按局部序号抽取两张无人物底图。
        data=subprocess.check_output(['ffmpeg','-loglevel','error','-ss','11','-i',str(source),
              '-vf',r'select=eq(n\,5)+eq(n\,41)','-frames:v','2','-fps_mode','passthrough',
              '-pix_fmt','rgb24','-f','rawvideo','-'])
        self.plates=np.frombuffer(data,np.uint8).reshape(2,1080,1920,3)
    def frame(self,n):
        im=self.plates[int(n>=305)].copy()
        if 271<=n<=304:
            k=next(v for v in reversed(KEYS) if v[0]<=n)
            orb(im,k)
            flame(im,k)
            breeze(im,n)
        return im
