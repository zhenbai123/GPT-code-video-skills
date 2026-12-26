"""三轨原画拆分与曝光表。片段范围 308–362，左右边缘保留少量原始墨线。"""
from pathlib import Path
import json
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
base=Path(__file__).resolve().parent/'cels'
table=base/'exposures.json'
def extract(src):
    base.mkdir(exist_ok=True)
    channels=['water','fire','wind']
    spans=[(0,744),(354,1466),(1142,1920)]
    tracks={c:dict(x=spans[k][0],y=0,keys={}) for k,c in enumerate(channels)}
    yy,xx=np.mgrid[0:1080,0:1920]
    def save(im,p):
        im.save(p,compress_level=2)
    def cut(im,n):
        # Contours are on twos in the scream and on ones in the energy rush
        left=696-.268*yy+3.3*np.sin(yy*.043)+2.1*np.cos(yy*.11+n*.67)
        right=1193+.21*yy+2.8*np.sin(yy*.053)+2.4*np.sin(yy*.11+n*.61)
        m1=np.clip((left-xx+.8)*.67,0,1)
        m2=np.clip((xx-right+.8)*.67,0,1)
        for k,c in enumerate(channels):
            if n<308+4*k: continue
            lo,hi=spans[k]
            cel=im.crop((lo,0,hi,1080))
            matte=[m1,1-m1-m2,m2][k][:,lo:hi]
            alpha=Image.fromarray(np.round(matte*255).astype('u1'))
            plane=Image.new('RGBA',cel.size)
            plane.paste(cel,mask=alpha)
            plane.putalpha(alpha)
            name=f'{c}/{n}.png'
            tracks[c]['keys'][str(n)]=name
            yield plane,base/name
    for c in channels:(base/c).mkdir(exist_ok=True)
    cmd=['ffmpeg','-v','error','-ss','12.5','-i',str(src),'-vf','scale=in_color_matrix=bt709:out_range=full','-frames:v','63','-f','rawvideo','-pix_fmt','rgb24','-']
    with sp.Popen(cmd,stdout=sp.PIPE) as decoder,ThreadPoolExecutor(3) as pool:
        tasks=[]
        for n in range(300,363):
            data=decoder.stdout.read(1920*1080*3)
            if n==305:save(Image.frombytes('RGB',(1920,1080),data),base/'sky.png')
            if n<308 or n<337 and n%2:continue
            for im,path in cut(Image.frombytes('RGB',(1920,1080),data),n):tasks.append(pool.submit(save,im,path))
        for task in tasks:task.result()
        if decoder.wait()!=0:raise RuntimeError('分屏拆层失败')
    table.write_text(json.dumps(tracks,indent=2))
class Panels:
    def __init__(self,src):
        if not table.exists():extract(src)
        self.tracks=json.loads(table.read_text())
        self.bg=Image.open(base/'sky.png').convert('RGB')
    def frame(self,n):
        out=self.bg.copy()
        for cfg in self.tracks.values():
            t=max((int(f) for f in cfg['keys'] if int(f)<=n),default=None)
            if t is None:continue
            with Image.open(base/cfg['keys'][str(t)]) as p:
                cel=p.convert('RGBA')
                out.paste(cel,(cfg['x'],cfg['y']),cel)
        return np.asarray(out)
if __name__=='__main__':
    import sys
    extract(sys.argv[1])

