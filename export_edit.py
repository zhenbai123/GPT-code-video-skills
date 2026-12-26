"""生成可重切的 FCP 7 XML 与 CMX 3600 EDL。移动工程后可重新运行本文件。"""
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "三相.mp4"
FPS, END, REEL = 24, 475, "SANXIANG"
# 每段起始帧。结束帧由后一段决定，按剪辑软件习惯采用左闭右开区间。
SHOTS = [
    (0,   "云海对峙", "Skyline"),
    (89,  "水珠升起", "Water"),
    (149, "掌心点火", "Flame"),
    (209, "逆光风旋", "Breeze"),
    (269, "三相合流", "Confluence"),
    (305, "空镜停顿", "Hold"),
    (308, "三联分屏", "Triptych"),
    (338, "能量破框", "Breakout"),
    (367, "赤焰俯冲", "Fire dive"),
    (384, "水流双螺旋", "Water helix"),
    (406, "风掠云端", "Wind pass"),
    (424, "三路汇聚", "Convergence"),
    (442, "黑白冲击", "Impact"),
    (446, "云洞展开", "Vortex"),
    (473, "落黑", "Black"),
]
MARKS = [(308, "左侧入画 · 水"), (312, "中间入画 · 火"), (316, "右侧入画 · 风")]

def shots():
    for i,(first, label, desc) in enumerate(SHOTS, 1):
        last = SHOTS[i][0] if i < len(SHOTS) else END
        yield i, first, last, label, desc

def tc(n):
    seconds, f = divmod(n, FPS)
    minutes, s = divmod(seconds, 60)
    h, m = divmod(minutes, 60)
    return f"{h:02d}:{m:02d}:{s:02d}:{f:02d}"

def add(parent, tag, value=None, **attrs):
    node = ET.SubElement(parent, tag, attrs)
    if value is not None:
        node.text = str(value)
    return node

def rate(parent):
    r = add(parent, "rate")
    add(r, "timebase", FPS)
    add(r, "ntsc", "FALSE")

def clock(parent, source=False):
    t = add(parent, "timecode")
    rate(t)
    add(t, "string", tc(0))
    add(t, "frame", 0)
    add(t, "displayformat", "NDF")
    if source:
        add(add(t, "reel"), "name", REEL)

def video_format(node):
    v = add(node, "samplecharacteristics")
    rate(v)
    add(v, "width", 1920)
    add(v, "height", 1080)
    add(v, "anamorphic", "FALSE")
    add(v, "pixelaspectratio", "square")
    add(v, "fielddominance", "none")

def audio_format(node):
    a = add(node, "samplecharacteristics")
    add(a, "depth", 16)
    add(a, "samplerate", 44100)

def source_file(node, full=False):
    f = add(node, "file", id="file-1")
    if full:
        add(f, "name", SOURCE.name)
        add(f, "pathurl", SOURCE.as_uri().replace("file:///", "file://localhost/", 1))
        rate(f)
        add(f, "duration", END)
        clock(f, source=True)
        media = add(f, "media")
        video_format(add(media, "video"))
        audio = add(media, "audio")
        audio_format(audio)
        add(audio, "channelcount", 2)

def clip(track, idx, title, first, last, kind, channel=1):
    attrs = {"premiereChannelType":"stereo"} if kind=="audio" else {}
    c = add(track, "clipitem", id=f"clipitem-{idx}", **attrs)
    add(c, "name", title)
    add(c, "enabled", "TRUE")
    add(c, "duration", END)
    rate(c)
    for prop,val in [("start",first),("end",last),("in",first),("out",last)]:
        add(c, prop, val)
    if kind=="video":
        add(c, "anamorphic", "FALSE")
        add(c, "pixelaspectratio", "square")
    source_file(c, full=idx==1)
    st = add(c, "sourcetrack")
    add(st, "mediatype", kind)
    add(st, "trackindex", channel)
    return c

def write_xml():
    x = ET.Element("xmeml", version="5")
    seq = add(x, "sequence", id="sequence-1")
    add(seq, "name", "三相 · 逐镜剪辑")
    add(seq, "duration", END)
    rate(seq)
    clock(seq)
    media = add(seq, "media")
    video = add(media, "video")
    video_format(add(video, "format"))
    vt = add(video, "track")
    for i,start,end,label,_ in shots():
        clip(vt, i, f"{i:02d}  {label}", start, end, "video")
    add(vt, "enabled", "TRUE")
    add(vt, "locked", "FALSE")
    # 同一条混音完整贯穿全片，左右声道成对关联。画面可独立修剪。
    audio = add(media, "audio")
    add(audio, "numOutputChannels", 2)
    audio_format(add(audio, "format"))
    group = add(add(audio, "outputs"), "group")
    add(group, "index", 1)
    add(group, "numchannels", 2)
    add(group, "downmix", 0)
    for side in (1,2):
        add(add(group, "channel"), "index", side)
    for side in (1,2):
        at = add(audio, "track", premiereTrackType="Stereo")
        ac = clip(at, len(SHOTS)+side, "三相 · 原声", 0, END, "audio", side)
        for ch in (1,2):
            link = add(ac,"link")
            add(link, "linkclipref", "clipitem-"+str(len(SHOTS)+ch))
            add(link, "mediatype", "audio")
            add(link, "trackindex", ch)
            add(link, "clipindex", 1)
            add(link, "groupindex", 1)
        add(at, "enabled", "TRUE")
        add(at, "locked", "FALSE")
        add(at, "outputchannelindex", side)
    for pos, label in MARKS:
        mk = add(seq,"marker")
        add(mk, "name", label)
        add(mk, "comment", f"第 {pos} 帧（从 0 起）")
        add(mk, "in", pos)
        add(mk, "out", -1)
    ET.indent(x, "  ")
    header = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n'
    SOURCE.with_suffix(".xml").write_text(header + ET.tostring(x,encoding="unicode")+"\n",encoding="utf-8")

def write_edl():
    lines=["TITLE: SANXIANG 24P","FCM: NON-DROP FRAME",""]
    def event(i, first, last, kind, note):
        pair = f"{tc(first)} {tc(last)}"
        lines.extend([f"{i:03d}  {REEL:<8} {kind:<5} C        {pair} {pair}",
                      f"* COMMENT: {note}",""])
    for i,first,last,_,desc in shots():
        event(i,first,last,"V",desc)
    event(len(SHOTS)+1,0,END,"AA","Continuous stereo mix")
    SOURCE.with_suffix(".edl").write_bytes(("\r\n".join(lines)+"\r\n").encode("ascii"))

if __name__=="__main__":
    write_xml()
    write_edl()
    print(f"已输出 {SOURCE.stem}.xml 和 {SOURCE.stem}.edl。时间线为 {FPS} fps，共 {END} 帧。")
    if not SOURCE.exists():
        print(f"本次仅生成剪辑表，导入软件前须将 {SOURCE.name} 放在同一目录。")
