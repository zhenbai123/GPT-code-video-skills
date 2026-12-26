# 三相 · 二维动画复刻案例

**复刻模型：GPT-6.3 Astra**  
使用 [video-code-studio](https://github.com/zhenbai123/GPT-code-video-skills) 拆镜和复核，使用 Python、C++ 和 FFmpeg 重绘特效并合成。1920 × 1080，24 fps，19.79 秒，保留原片 475 帧时长与 AAC 双声道原声。

![水、火、风三联画](preview.jpg)

[下载完整工程 ZIP](https://github.com/zhenbai123/GPT-code-video-skills/archive/refs/heads/case-sanxiang.zip) · [原视频](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/reference.mp4) · [复刻视频](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/%E4%B8%89%E7%9B%B8.mp4) · [逐镜拆解报告](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/%E6%8B%86%E8%A7%A3/report.html)

解压后用浏览器打开 **对比.html**，拖动分界线对照两个版本。使用方向键逐帧查看。**拆解/report.html** 可独立离线打开，涵盖 11 个镜头段落、关键帧和中英文提示词。

## 三个值得逐帧看的地方

| 时间 | 画面 | 工程入口 |
| --- | --- | --- |
| 11.21 秒 | 水球、火苗与风带在两张天空空镜上沿测量轨迹运动 | [confluence.py](confluence.py) |
| 12.83 秒 | 蓝、红、绿分屏每隔四帧依次进入，117 张透明画片独立编排 | [曝光表](cels/exposures.json) · [panels.py](panels.py) |
| 18.42 秒 | 斩线、爆发、反相和双环，四帧分别绘制 | [impact.py](impact.py) |

原始素材为 miramusic-2133722520901882332.MP4（工程中命名为 reference.mp4）。复刻保留原片人物绘制、表演、场景和部分特效，重新合成云雾、光影和粒子。模型标注仅指本次复刻工作。原始视听素材及其衍生画面权利归原权利人所有。

## 重新渲染

准备 Python 3.9、NumPy、Pillow、clang++、ffmpeg 和 ffprobe。在解压后的工程根目录执行以下命令，详细参数见 [制作说明](NOTES.md)。

```sh
python3 render.py --preview --frames 142 192 241 292 332 443 454
python3 render.py --out 新版本.mp4
```

[镜头与着色](paint.cpp) · [光效和粒子](fx.py) · [云层](vapor.py) · [渲染入口](render.py) · [合成参数](look.json) · [剪辑导出](export_edit.py)

需要重剪时，运行 `python3 export_edit.py` 生成指向本地成片的 XML 和 EDL。时间线分为 15 个动作段，声音连续。

#### 三相逐镜拆解报告

从总览、故事板、音轨时间轴到全部 11 个镜头，点击图片可放大查看。

![报告总览](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/01.jpg)

![故事板](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/02.jpg)

![音轨时间轴](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/03.jpg)

![镜头 1](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/04.jpg)

![镜头 2](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/05.jpg)

![镜头 3](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/06.jpg)

![镜头 4](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/07.jpg)

![镜头 5](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/08.jpg)

![镜头 6](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/09.jpg)

![镜头 7](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/10.jpg)

![镜头 8](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/11.jpg)

![镜头 9](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/12.jpg)

![镜头 10](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/13.jpg)

![镜头 11](https://raw.githubusercontent.com/zhenbai123/GPT-code-video-skills/case-sanxiang/screens/14.jpg)
