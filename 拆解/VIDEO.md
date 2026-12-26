---
source_file: miramusic-2133722520901882332.MP4
lang: zh-CN
duration_sec: 19.792
resolution: 1920x1080
aspect: 16:9 横屏
fps: 24.0
shots_count: 11
cuts_per_min: 30.3
has_audio: true
bpm_est: null
transcoded: false
readers: [deterministic_probe, agent]
review_status: verified
made_mix: {"anim_2d": 100.0}
---

# VIDEO.md — `miramusic-2133722520901882332.MP4` 逆向拆解与提示词反推拆片包

## 一句话结论

- **制作占比（推断）**：2D 动画 100%（`11` 镜，`19.792s`，`1920×1080 @ 24.0fps`；已复核）。
- **声音与节奏**：有声 (`-20.3 dB`, max `-2.3 dB`), `30.3` 刀/分.
- **核心梗概：**云海上，三人各自唤出水、火与风。三次重击切出三张脸，元素能量冲破画框，在云层中央撞出一个圆洞。全片 475 帧，以下按 11 个自动检测的段落整理，分屏与快切的具体动作落点见各段帧号。
- **Hook**: 开场从云隙看见田野，结尾三人击开云层，露出同一片地貌。

## 拆片包文件地图（逐层读取，极省 Token）

| Path | Tokens | Content |
|---|---:|---|
| `report.html` | Browser | Standalone interactive visual report (built-in live 6-language toggle) |
| `storyboard.jpg` | Vision | Full-video storyboard grid — inspect first |
| `video/timeline.md` | ~1.5k | One-line-per-shot timeline (`~` = inferred, plain = observed) |
| `video/rhythm.md` | ~0.8k | Exact `@frame` cut points, 0.5s motion curve, BPM & beat-sync |
| `video/cast.md` | ~0.6k | Locked visual style, characters, settings & real materials |
| `video/sound.md` | ~0.8k | Audio loudness, `audio.png` waveform, voice/BGM/SFX verification |
| `video/packaging.md` | ~0.6k | Subtitles, stickers, PiP & persistent overlays (isolated from base) |
| `video/remake.md` | ~1.5k | Per-shot reverse prompts, pure-code specs & `remake/mine.json` guide |
| `video/shots/001.md..` | On-demand | Per-shot deep dossier (3-frame strip, evidence, prompts & code spec) |
| `review_tasks.json` | ~1k | Multimodal visual review queue & `review_answers.json` template |

## 不确定点与核验提示

- 所有镜头均已完成看图复核融合；若存在置信度 `<70%` 的低置信镜头，已在对应单镜档案中注明反方证据。

- 帧号从 0 起算。逐段标题和动作表首尾均计入，JSON 中的 end_frame 为下一段起点。
- 只判断视觉形式。原始工程与分轨、具体制作工具及是否使用 AI 均无法由当前成片确认。
- 听音复核后未发现持续乐拍。算法给出的 162 BPM 仅为候选值，原始测量保存在 breakdown.json 的 audio_probe_before_listening 字段。
