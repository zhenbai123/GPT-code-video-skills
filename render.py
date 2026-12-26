"""三相 · 24 fps. python3 render.py [source] [--preview]"""
from pathlib import Path
import subprocess as sp,ctypes as ct,json,sys,os,argparse
from concurrent.futures import ThreadPoolExecutor
from collections import deque
from PIL import Image
import numpy as np
import fx,impact,confluence,vapor,panels
ROOT=Path(__file__).resolve().parent
CACHE=ROOT/'work'
CACHE.mkdir(exist_ok=True)
DEFAULT=Path.home()/'Downloads'/'miramusic-2133722520901882332.MP4'
if (ROOT/'reference.mp4').is_file():DEFAULT=ROOT/'reference.mp4'
cli=argparse.ArgumentParser()
cli.add_argument('source',nargs='?',type=Path,default=DEFAULT)
cli.add_argument('--preview',action='store_true')
cli.add_argument('--out',type=Path,default=ROOT/'三相.mp4')
cli.add_argument('--jobs',type=int,default=3)
cli.add_argument('--frames',nargs='+',type=int,default=[20,88,103,142,184,241,263,292,314,330,339,358,367,380,396,414,432,443,445,450,463])
args=cli.parse_args()
src=str(args.source.resolve())
if args.out.resolve()==Path(src):raise ValueError('请使用不同的输出文件名')
data=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',src]))['streams'][0]
if (data['width'],data['height'],int(data['nb_frames']),data['r_frame_rate'])!=(1920,1080,475,'24/1'):
    raise ValueError('此工程的关键帧和光源坐标对应 1920×1080，24 fps，475 帧的参考片')
lib=CACHE/('paint.dylib' if sys.platform=='darwin' else 'paint.so')
if not lib.exists() or (ROOT/'paint.cpp').stat().st_mtime>lib.stat().st_mtime:
    sp.run(['clang++','-std=c++17','-O3','-ffast-math','-fPIC','-dynamiclib' if sys.platform=='darwin' else '-shared',str(ROOT/'paint.cpp'),'-o',str(lib)],check=True)
paint=ct.CDLL(str(lib)).compose
paint.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_void_p]
paint.restype=None
look=json.loads((ROOT/'look.json').read_text())
knobs=np.array([look[k] for k in ['ink','paint','light','magic','lens','air','camera']],np.float32)
sky=confluence.Confluence(src)
mist=vapor.Vapor()
strips=panels.Panels(src)
def make(n,input_bytes):
    if n>=473:return bytes(1920*1080*3)
    if 442<=n<446:return impact.frame(n).tobytes()
    if 269<=n<308:
        plate=sky.frame(n)
    elif 308<=n<363:
        plate=strips.frame(n)
    else:
        plate=np.frombuffer(input_bytes,np.uint8).reshape(1080,1920,3)
    pts=np.array([[x,y,r,b,*c] for x,y,r,b,c in fx.glow_sources(n)],np.float32)
    emit=fx.render(n)
    out=np.empty_like(plate)
    paint(n,plate.ctypes.data,emit.ctypes.data,out.ctypes.data,pts.ctypes.data,len(pts),knobs.ctypes.data)
    if (n<89 or n>=446) and look['cloud']>0:
        p=Image.fromarray(out)
        f=mist.layer(n).resize(p.size,Image.Resampling.BILINEAR)
        p.paste(f,(0,0),f.getchannel('A').point(lambda a:a*look['cloud']))
        return p.tobytes()
    return out.tobytes()
def frames():
    ns=sorted(set(args.frames)) if args.preview else list(range(475))
    cmd=['ffmpeg','-nostdin','-v','error','-i',src,'-map','0:v:0','-vf']
    select='select='+'+'.join('eq(n\\,%d)'%n for n in ns)+',' if args.preview else ''
    cmd += [select+'scale=in_color_matrix=bt709:out_range=full','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-']
    with sp.Popen(cmd,stdout=sp.PIPE) as reader, ThreadPoolExecutor(max_workers=args.jobs) as pool:
        q=deque()
        for n in ns:
            data=reader.stdout.read(1920*1080*3)
            if len(data)!=1920*1080*3:raise RuntimeError('缺少源帧 '+str(n))
            q.append((n,pool.submit(make,n,data)))
            if len(q)>args.jobs+2:
                m,job=q.popleft()
                yield m,job.result()
        for m,job in q:yield m,job.result()
        if reader.wait()!=0:raise RuntimeError('解码失败')
if args.preview:
    for n,b in frames():
        img=Image.frombytes('RGB',(1920,1080),b)
        img.save(CACHE/f'frame{n:03d}.png',compress_level=2)
        img.resize((768,432),Image.Resampling.LANCZOS).save(CACHE/f'proof{n:03d}.jpg',quality=95)
        print(n,flush=True)
else:
    tmp=args.out.with_suffix('.pending.mp4')
    with sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-i',src,
         '-map','0:v:0','-map','1:a:0','-map_metadata','-1','-c:a','copy','-c:v','libx264','-threads','4','-preset','fast','-crf','15',
         '-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',
         '-metadata','title=三相',str(tmp)],stdin=sp.PIPE) as writer:
        for n,b in frames():
            writer.stdin.write(b)
            if n%24==0: print('Frame',n,'/475',flush=True)
        writer.stdin.close()
        if writer.wait()!=0:raise RuntimeError('编码失败')
    tmp.replace(args.out)
    print(args.out)

