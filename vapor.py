"""Procedural sunlight and vapor on a 960x540 compositing plane."""
import math
import numpy as np
from PIL import Image,ImageChops

def _saturate(x):
    return np.clip(x,0.,1.)

def _smooth(x):
    x=_saturate(x)
    return x*x*(3.-2.*x)

def _field(width,height,streak,seed):
    """Multiscale density. Sun-facing slopes and pearly ridges are picked out in white."""
    random=np.random.default_rng(seed)
    density=np.zeros((height,width),dtype=np.float32)
    for r,w in ((100,1.),(49,.74),(24,.51),(11,.33),(6,.205),(3,.127),(1.5,.07)):
        plane=random.standard_normal((round(height/r)+3,round(width/(r*streak))+3),dtype=np.float32)
        if streak>2:
            plane[:,-2:]=plane[:,:2]
        layer=np.asarray(Image.fromarray(plane).resize((width,height),Image.Resampling.BICUBIC))
        density+=w*layer
    density=(density-density.mean())/density.std()
    if streak>2:
        # Smoothly bridge the angular seam before wrapping the painted strips.
        z=_smooth(np.linspace(0,1,192,dtype=np.float32))
        density[:,:192]=density[:,:192]*z+density[:,-192:]*(1-z)
        density=density[:,:-192]
    light=np.zeros_like(density)
    for d,k in ((3,.22),(12,.32),(29,.27)):
        light+=k*(np.roll(density,(-d,d//2),(0,1))-density)
    t=_saturate(.44+.22*density+.57*light)
    t=.69*t+.31*_smooth((t-.33)*3.9)
    fog=_smooth((density+.73)/2.1)
    cap=_smooth((density+.09)*1.14)
    strength=(.50*fog+.50*cap)*(.75+.25*t)
    a=np.empty((*density.shape,4),np.uint8)
    for j,color in enumerate((149,190,209)):
        a[:,:,j]=(color+(255-color)*t).astype('uint8')
    a[:,:,3]=(255*strength).astype('uint8')
    return Image.fromarray(a)

class Vapor:
    def __init__(self):
        self.wind=_field(2100,830,1.37,138)
        self.spiral=np.asarray(_field(2240,490,3.62,991))
        y,x=np.mgrid[:540,:960].astype(np.float32)
        side=_smooth((np.abs(x-475)-300)/180.)
        bottom=_smooth((y-336)/221)
        self.skirt=Image.fromarray(np.uint8(103*bottom+43*side*(1.-bottom)*_smooth((y-115)/218)))
        self.fog=Image.fromarray(np.uint8(63*_smooth((y-386)/144)+22*side*_smooth((y-294)/216)))
        dx=x-421
        dy=(y-364)*1.09
        self.radius=r=np.hypot(dx,dy)
        self.turn=np.arctan2(dy,dx)*(2048/(2.*math.pi))
        self.roll=(self.turn+r*1.26+12*np.sin(self.turn*(10*math.pi/2048)+r*.03))
        self.rad=r+6*np.sin(self.turn*(6*math.pi/2048)+r*.051)+3*np.sin(self.turn*(20*math.pi/2048)+r*.03)
        cut=np.ones_like(r)
        for a,b,w,h in ((521,120,42,68),(291,339,38,39),(584,320,50,39)):
            cut*=_smooth((((x-a)/w)**2+((y-b)/h)**2-.45)*.65)
        self.limit=cut
    def layer(self,n):
        if 0<=n<=88:
            p=n/88
            def drift(x,y,tilt,scale,weight):
                # Clouds on two planes have different depth, drift and apparent size.
                a=scale*math.cos(tilt)
                b=scale*math.sin(tilt)
                im=self.wind.transform((960,540),Image.Transform.AFFINE,
                     (a,-b,x+480*(1-a)+270*b,b,a,y+270*(1-a)-480*b),
                     Image.Resampling.BILINEAR)
                im.putalpha(ImageChops.multiply(im.getchannel('A'),weight))
                return im
            a=drift(92+786*p,205-108*p,.081+.168*p,.98-.104*p,self.skirt)
            b=drift(307+942*p,330-176*p,.142+.22*p,.72-.095*p,self.fog)
            out=Image.alpha_composite(a,b)
            out.putalpha(out.getchannel('A').point(lambda z:min(z,140)))
            return out
        if 446<=n<=472:
            # The expanding bowl leaves a clear view of the farmland. The initial
            # acceleration gives way to a slowly revolving sheet of torn vapor.
            dt=n-446.
            growth=max(0.,dt-2.)
            rim=91+179*(1.-math.exp(-growth*.22))
            phase=156*(1.-math.exp(-dt*.1))
            row=self.rad-rim
            a=(self.roll+phase).astype(np.int32)&2047
            b=np.clip((row+170).astype(np.int32),0,489)
            rgba=self.spiral[b,a]
            edge=_smooth((row+104.)/82.)*_smooth((141.-row)/99.)
            thin=_smooth((row+62)/42)*_smooth((43-row)/41)
            rgba[:,:,3]=np.uint8(rgba[:,:,3]*self.limit*(edge*.37+thin*.17)*min(1.,.38+dt*.25))
            return Image.fromarray(rgba)
        return Image.new('RGBA',(960,540))
