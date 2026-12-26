"""Animated light drawings. All keyframes are absolute 24 fps exposures."""
from math import sin,cos,pi,exp,hypot
from random import Random
from PIL import Image,ImageDraw
import numpy as np
W,H=1920,1080
def track(n,path):
    for a,b in zip(path,path[1:]):
        if n<=b[0]:
            u=max(0,(n-a[0])/(b[0]-a[0]))
            return tuple(p+(q-p)*u for p,q in zip(a[1:],b[1:]))
    return path[-1][1:]
water=[[(121,1104,630,33),(123,1046,480,40),(125,1006,425,58),(128,984,374,53),(133,973,350,54),(138,944,312,53),(148,929,294,52)],
       [(127,1130,345,12),(129,1192,230,37),(131,1194,167,62),(134,1181,111,86),(138,1183,83,87),(148,1184,25,90)],
       [(130,1142,686,43),(133,1169,607,72),(135,1194,569,60),(142,1199,534,62),(148,1195,512,62)]]
fire=[(173,1000,535,0),(174,1000,519,28),(176,948,525,54),(179,936,468,106),(181,933,475,91),(183,916,450,67),(189,925,430,64),(193,900,460,61),(200,895,455,60),(208,875,444,70)]
wind=[(224,1190,-75,165),(232,1187,262,205),(241,1180,725,226),(247,1160,965,251),(255,1140,1175,263),(268,1330,1230,282)]
def col(c,p):
    return tuple(min(255,max(0,round(x*p))) for x in c)
ice=(107,222,255); amber=(255,129,39); jade=(189,255,114)
def glow_sources(n):
    if 121<=n<149:
        return [(x,y,2.45*r,0.33,ice) for a in water if n>=a[0][0] for x,y,r in [track(n,a)]]
    if 174<=n<209:
        x,y,r=track(n,fire)
        return [(x,y,r*3.6,.52+.08*sin(n),amber),(x,y+54,r*.89,.48,(255,214,87))]
    if 225<=n<269:
        x,y,r=track(n,wind)
        return [(x,y,356,.26,jade)]
    return []

class Painter:
    def __init__(self):
        self.img=Image.new("RGB",(W,H))
        self.d=ImageDraw.Draw(self.img)
    def crescent(self,points,width,c):
        a,b=[],[]
        l=len(points)-1
        for i,(x,y) in enumerate(points):
            bx,by=points[min(l,i+1)]
            ax,ay=points[max(0,i-1)]
            h=width*(max(0,sin(i*pi/l))**.72)/max(.01,hypot(bx-ax,by-ay))
            dx,dy=(by-ay)*h,(ax-bx)*h
            a.append((x+dx,y+dy)); b.append((x-dx,y-dy))
        self.d.polygon(a+b[::-1],fill=c)
    def glint(self,x,y,r,c,v=1,angle=.23):
        for k in range(2):
            a=angle+pi/2*k
            dx=cos(a)*r*(.65 if k else 1); dy=sin(a)*r*(.65 if k else 1)
            self.crescent([(x-dx,y-dy),(x,y),(x+dx,y+dy)],max(.72,r*.047),col(c,v))
        r=max(1,r*.109)
        self.d.ellipse((x-r,y-r,x+r,y+r),col((255,255,248),v))
    def fleck(self,x,y,w,h,a,c):
        dx,dy=w*cos(a),w*sin(a)
        ux,uy=-h*sin(a),h*cos(a)
        self.d.polygon([(x-dx,y-dy),(x+ux,y+uy),(x+dx,y+dy),(x-ux,y-uy)],c)
    def droplet(self,x,y,r,v):
        if r<=.7:return
        self.d.ellipse((x-r,y-r,x+r,y+r),col((24,93,117),v),col(ice,v*.83),max(1,int(r*.11)))
        self.d.arc((x-.81*r,y-.76*r,x+.78*r,y+.83*r),38,142,col(ice,v*.71),max(1,int(r*.25)))
        self.d.ellipse((x+.01*r,y-.8*r,x+.61*r,y-.29*r),col((236,255,255),v))
    def watermagic(self,n):
        for i,path in enumerate(water):
            t=n-path[0][0]
            if t<0:continue
            x,y,r=track(n,path)
            for k,a in enumerate((.64,3.24)):
                a+=.056*t+i
                self.crescent([(x+cos(a+j*.043)*r*.97,y+sin(a+j*.043)*r*.93) for j in range(18)],2.1,col(ice,.57))
            v=exp(-((t-[6,9,14][i])/2.35)**2)
            if v>.02:self.glint(x+.44*r,y-.76*r,8+v*33,(211,253,255),v,-.27)
            rng=Random(237+i)
            for j in range(12):
                b=rng.uniform(-3,18); a=rng.uniform(0,2*pi); speed=rng.uniform(2,10); size=rng.uniform(2,10)
                age=t-b
                if not 0<age<17: continue
                p=sin(age*pi/17)**.56
                xx=x+cos(a)*(r+age*speed)+sin(age*.36)*9
                yy=y+sin(a)*(r+.56*age*speed)-age*3
                self.droplet(xx,yy,size*p,p*.9)
    def ignition(self,n):
        rng=Random(541)
        x,y,r=track(n,fire)
        if n<174:return
        # Cores shaped like crooked ink tongues
        for i in range(3):
            a=n*.56+i*3.8
            length=r*(1.16+.6*cos(a))
            pts=[]
            for j in range(22):
                u=j/21
                pts.append((x+r*((i-1)*(.1+u*.47)+.17*sin(5*u+a)*u+.16*sin(8*u+a)), y+r*.96-u*length))
            self.crescent(pts,r*(.12 if i!=1 else .21),col((255,155,28),.7+.15*sin(a)))
        for k in range(106):
            b=rng.uniform(174,210); a=rng.uniform(-1,1); vel=rng.uniform(9,33)
            sz=rng.uniform(1.5,7); life=rng.uniform(7,24)
            t=n-b
            if not 0<t<life:continue
            p=sin(t*pi/life)**.6
            xx=x+a*(28+t*10+sin(t*.35)*29)-.18*t*t
            yy=y+22-vel*t+.07*t*t
            self.fleck(xx,yy,sz*p*2.4,sz*p*.63,-1.6+.43*sin(a*10+t*.5),col((255,92+74*(k%3),21),p))
            if k%10==1:self.glint(xx,yy,sz*2,amber,p)
    def breeze(self,n):
        rng=Random(153)
        x,y,r=track(n,wind)
        t=n-225
        for i in range(22):
            a=rng.uniform(0,6.28)-t*rng.uniform(.13,.34)
            rad=r*rng.uniform(.41,1.82)
            lng=rng.uniform(.22,1.35)
            p=min(1,t*.15)*(.52+.49*sin(a*3+i))
            if p<.09:continue
            pts=[]
            for j in range(39):
                u=j/38
                q=a+u*lng; rr=rad*(1-.16*u)
                pts.append((x+cos(q)*rr+rr*.21*sin(q),y+sin(q)*rr*1.22))
            self.crescent(pts,rng.uniform(1.1,3.3),col((196,255,146),.79*p))
            if i%3==1:self.glint(*pts[-3],12,jade,p*.88)
        for j in range(70):
            theta=rng.uniform(0,6.28)-t*rng.uniform(.021,.085)
            radius=rng.uniform(195,700)
            v=max(0,sin(t*.26+j))*min(1,t/6)
            xx=x+cos(theta)*radius
            yy=y+sin(theta)*radius-t*6
            if v>.12:self.fleck(xx,yy,rng.uniform(2,10)*v,1.9*v,theta+1.57,col(jade,v*.76))

    def triptych(self,n):
        rng=Random(1128)
        # Three hard brush wedges. Glancing, colored energy at the advancing edge
        for k,f in enumerate([308,312,316]):
            if n<f:continue
            t=n-f
            c=[ice,amber,jade][k]
            if k<2 and n<361:
                x0,x1=[(696,406),(1193,1420)][k]
                def edge(y):
                    return x0+(x1-x0)*y/H+3*sin(y*.036)+2*cos(y*.07)
                for i in range(3):
                    y0=rng.randint(-1170,240)+(t*66)%1420
                    s=1 if k==1 else -1
                    off=s*rng.uniform(15,33)
                    l=rng.randint(305,871)
                    pts=[(edge(y)+off+sin(j*1.1),y) for j in range(30) for y in [y0+l*j/29]]
                    self.crescent(pts,1.7 if i else 4.3,col(c,.53*exp(-t/4)+.16))
            for j in range(64):
                x=rng.uniform(0,1920); y=(rng.uniform(0,1500)-t*rng.uniform(14,43))%1500
                q=rng.uniform(0,1); a=rng.uniform(-.15,.15)
                if y>1090 or not [x<695-y*.26,743-y*.24<x<1142+y*.24,x>1206+y*.25][k]:continue
                a+=(-1.57+.17*(1-k))
                p= (.32+.67*(sin(t*.25+j)**2))*min(1,.27+max(0,n-325)*.064)
                self.fleck(x,y,1+q**3*27,1+q*2,a,col(c,p))
    def jets(self,n):
        rng=Random(12800)
        # perspective streaks converge into the screen; near fragments
        # traverse the frame faster than those close to the vanishing point.
        if n<=386:
            x,y=track(n,[(365,960,535),(369,1510,240),(377,1450,519),(382,1250,400),(386,682,260)])
            c=amber; p=min(1,(n-364)/5)
        elif n<=406:
            x,y=track(n,[(387,801,974),(393,908,518),(399,1041,568),(405,975,492)])
            c=ice; p=min(1,(n-385)/6)*min(1,(407-n)/4)
        elif n<=423:
            x,y=track(n,[(407,927,221),(415,949,555),(419,821,889),(423,1015,520)])
            c=jade; p=min(1,(n-406)/9)
        else:
            x,y=track(n,[(424,830,499),(431,878,680),(441,805,723)])
            c=(255,241,213); p=(n-423)/19
        for j in range(168):
            a=rng.random()*pi*2
            z=(rng.random()+n*rng.uniform(.034,.105))%1
            r=310+z*z*1300
            size=rng.random()**2
            px=x+r*cos(a);py=y+.74*r*sin(a)
            if not (-180<px<2100 and -180<py<1260):continue
            amp=(.28+size*.72)*p*min(1,z*2)
            cc=c if n<424 else [ice,amber,jade][2 if sin(a)<-.68 else int(cos(a)>0)]
            if j%4==0:
                self.fleck(px,py,(13+142*size)*z,1+1.8*size,a,col(cc,amp*.65))
            elif size>.79 and n in range(386,407):
                self.droplet(px,py,14*z*size,amp)
            else:
                self.fleck(px,py,(3+12*size)*z,1+size*2.8,a,col(cc,amp*.99))
        if n<372:
            for j in range(65):
                a=rng.random()*pi*2; r=(n-363)*rng.uniform(63,211)
                self.fleck(920+cos(a)*r,529+sin(a)*r,rng.uniform(8,88),rng.uniform(1,7),a,col([ice,jade,amber][j%3],min(1,(372-n)*.25)))
    def wake(self,n):
        rng=Random(77)
        t=n-448
        if t<=0:return
        r=930*(1-exp(-t*.233))
        for j in range(21):
            a=rng.uniform(0,6.28)-.024*t
            w=rng.uniform(.4,1.75)
            rr=r*rng.uniform(.77,1.29)
            pts=[(796+rr*cos(a+i*w/52),706+.89*rr*sin(a+i*w/52)) for i in range(53)]
            self.crescent(pts,rng.uniform(.84,6.7),col((207,245,255),.87*exp(-.122*t)))
        for j in range(140):
            a=rng.uniform(0,6.28)-.014*t
            rr=rng.uniform(0,521)+t*rng.uniform(8,52)
            self.fleck(810+rr*cos(a),706+rr*sin(a),rng.uniform(2,21),rng.uniform(.7,3),a+.97,col((221,250,255),.78*exp(-.051*t)))
def render(n):
    p=Painter()
    if 121<=n<149:p.watermagic(n)
    elif 173<=n<209:p.ignition(n)
    elif 225<=n<269:p.breeze(n)
    elif 308<=n<365:p.triptych(n)
    elif 365<=n<442:p.jets(n)
    elif 446<=n<473:p.wake(n)
    return np.asarray(p.img)

