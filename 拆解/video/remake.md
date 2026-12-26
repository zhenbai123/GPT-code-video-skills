# 复刻执行方案与逐镜反推提示词总表

> 使用本地 `remake` 命令可将用户新生成或重拍的镜头精准按原时间线拼回成片：创建 `remake/mine.json`（格式 `{"results": {"1": {"video": "/绝对路径/shot1.mp4"}}}`），然后运行 `python3 scripts/reverse_video_probe.py remake <本目录>`。

## Shot #01（0:00.00–0:03.71 / `@0–@88` / 3.71s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_001.jpg` ｜ 首帧 `shots/shot_001_first.jpg` ｜ 尾帧 `shots/shot_001_last.jpg`
- **实测色板**：#ddeeee, #eeffff, #ddeeff, #eeeeee, #ccddee ｜ 重复帧率 `0%` ｜ 平坦度 `21%`
- **画面客观描述**：前景两人背对镜头，云隙下有河道和格状田野，第三人悬在远处。
- **判定证据**：线描人物与柔边云团质感分明，发梢逐束变形，投影是成块明暗。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。白云映着浅蓝天空，红发在左下，蓝发在右下，绿发在远处上方。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。镜头掠过云海向前缓推，地平线逐渐倾斜。保持三角站位，近处两人的发丝和衣摆持续起伏，远处田野移动更慢。音效取自原片，风声、轻微衣料响。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Drift forward and bank above cloud gaps and fields. Hold the triangle with red near left, blue near right and green far ahead. Let hair and hems ripple while the distant land moves more slowly. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@0–88（含首尾）。@0–88 分开远地、近云、三人，按景深差速平移并旋转。保留发丝变形，@89 硬切。 主色参考 #ddeeee、#eeffff、#ddeeff。

## Shot #02（0:03.71–0:06.21 / `@89–@148` / 2.50s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_002.jpg` ｜ 首帧 `shots/shot_002_first.jpg` ｜ 尾帧 `shots/shot_002_last.jpg`
- **实测色板**：#113377, #113366, #224488, #112266, #88bbbb ｜ 重复帧率 `54%` ｜ 平坦度 `56%`
- **画面客观描述**：蓝发角色抬手到胸前，透明水珠依次掠过脸侧和额头。
- **判定证据**：发卷、海军领和耳饰有明确轮廓，水珠亮边和透明内色层次独立。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。蓝发、贝壳状耳饰、青色水手领，后方蓝天与云带，右侧有虚焦发丝。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。从手臂垂下开始，抬手至胸前并仰头。让几颗高光清晰的水珠从手边错时上浮，经面颊到额前，保留眼神。音效取自原片，水泡轻响。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Raise one hand to the chest and look up. Float translucent beads with crisp highlights past the cheek toward the forehead in staggered arcs, keeping the eyes readable. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@89–148（含首尾）。@98 抬臂，@110 手到胸前，@121 指旁发光，@126 颊侧成珠，@131 升至额前，@134 再亮。水泡音落在 @122、126、132。 主色参考 #113377、#113366、#224488。

## Shot #03（0:06.21–0:08.71 / `@149–@208` / 2.50s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_003.jpg` ｜ 首帧 `shots/shot_003_first.jpg` ｜ 尾帧 `shots/shot_003_last.jpg`
- **实测色板**：#224444, #223344, #113377, #112222, #663311 ｜ 重复帧率 `0%` ｜ 平坦度 `50%`
- **画面客观描述**：越过青色发梢看向红发角色。她翻掌，一团火从指间冒出，缩成竖焰。
- **判定证据**：发束以大片红褐阴影分层，火苗为黄芯橘边的逐帧变形色块。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。红发侧影与白色火纹外套置左，右侧遮入虚焦青发和耳饰。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。保持越肩视角和右前景遮挡，红发角色抬手翻掌。指间火星瞬间膨胀，收束为掌上短焰，余烬向上散。音效取自原片，扑响、细碎燃烧声。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Hold an over-the-shoulder view past soft teal hair. The red-haired figure turns her palm up. A spark flares, settles into an upright flame and sheds small embers. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@149–208（含首尾）。@155 抬手，@170 翻掌，@173 火星、@174 起焰、@176 放大、@182 收束。火焰根部跟掌心，右前景置顶。 主色参考 #224444、#223344、#113377。

## Shot #04（0:08.71–0:11.21 / `@209–@268` / 2.50s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_004.jpg` ｜ 首帧 `shots/shot_004_first.jpg` ｜ 尾帧 `shots/shot_004_last.jpg`
- **实测色板**：#886644, #667744, #557755, #224488, #557766 ｜ 重复帧率 `0%` ｜ 平坦度 `55%`
- **画面客观描述**：镜头从缠带的足踝向上摇，绿色旋带从手边绕过身体，逆光照亮发缘。
- **判定证据**：足踝缠带的明暗边界、发束外轮廓和风纹均为绘制线条与色面。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。仰拍凌空双足与浅色缠带，一束长绿发掠过蓝天。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。镜头向上摇，绿色风带从手边绕出并在身体前后交错。逆光勾亮发缘，角色短暂闭眼再睁开，细带甩向右方。音效取自原片，旋风逐渐抬高。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Tilt up from the wrapped ankles. Green ribbons curl around the hand and cross in front of and behind the body. Rim-light the hair, blink once and send a strand off to the right. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@209–268（含首尾）。@209 起摇，@227 手与旋带入画，@242 风纹渐亮，@255 闭眼，@257 睁眼，@262 绿带飞向画右。旋带按遮挡关系分前后层。 主色参考 #886644、#667744、#557755。

## Shot #05（0:11.21–0:13.17 / `@269–@315` / 1.96s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_005.jpg` ｜ 首帧 `shots/shot_005_first.jpg` ｜ 尾帧 `shots/shot_005_last.jpg`
- **实测色板**：#113377, #113366, #224488, #112266, #225599 ｜ 重复帧率 `72%` ｜ 平坦度 `92%`
- **画面客观描述**：水珠、火苗和绿色细带掠入蓝天，短暂清空后蓝、红两格依次入画。
- **判定证据**：光点有绘制亮边，转场后的脸部出现浓黑排线和不规则墨边。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。深蓝渐变天空，低处薄云，大面积留白。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。一颗水珠从左上、一簇火从右上驶来，绿色细线随后从左飞入。减速、清空三帧，再用两道斜切墨框依次亮出蓝发与红发面孔。音效取自原片，单滴水声、两记重击。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Bring a water bead from the upper left, a flame from the upper right and a green strand from the left. Decelerate, clear the sky for three frames, then reveal blue and red faces in successive angled ink panels. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@269–315（含首尾）。@271 水珠，@273 火苗，@282 绿带，@305–307 空天，@308 左蓝、@312 中红硬入。音效重击 @309、313。 主色参考 #113377、#113366、#224488。

## Shot #06（0:13.17–0:13.58 / `@316–@325` / 0.42s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_006.jpg` ｜ 首帧 `shots/shot_006_first.jpg` ｜ 尾帧 `shots/shot_006_last.jpg`
- **实测色板**：#bbddaa, #bb4422, #000000, #eeddbb, #bb4433 ｜ 重复帧率 `10%` ｜ 平坦度 `30%`
- **画面客观描述**：绿发角色填满右侧空位，三人抬头张口，眉眼逐渐收紧。
- **判定证据**：三格脸部的发线和阴影排线随动作更换，斜黑界线保持分隔。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。左蓝中红右绿，三张近脸由两条不规则黑墨斜线分割。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。绿发面孔补入右格。三人在各自格内抬头，瞪眼并张口呐喊。保留粗黑排线和错开的肩颈动作。音效取自原片，第三次重击接无词喊声。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Complete the right panel with green. All three lift their heads, widen their eyes and start shouting inside the ink borders. Offset shoulder motion slightly between panels. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@316–325（含首尾）。@316 右绿入画，@317 重击，@320 呐喊。保持左右斜遮罩和中央梯形，约两帧一姿势，@325 仍有明确面部线条。 主色参考 #bbddaa、#bb4422、#000000。

## Shot #07（0:13.58–0:14.00 / `@326–@335` / 0.42s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_007.jpg` ｜ 首帧 `shots/shot_007_first.jpg` ｜ 尾帧 `shots/shot_007_last.jpg`
- **实测色板**：#ffddaa, #000000, #442211, #552211, #eeeedd ｜ 重复帧率 `0%` ｜ 平坦度 `24%`
- **画面客观描述**：三人嘴形继续张大，水蓝、橙红与嫩绿逐渐照亮下颌。
- **判定证据**：同一分格下，口腔、瞳孔和发线成组换形，面部可见粗细不一的笔触。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。延续蓝红绿三格，三人目光朝前，口部张开，暗部可见短排线。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。保持斜框和三人视线方向。嘴形张到最大，短排线跟随面颊变形，画面底部开始透出各自的元素光。音效取自原片，无词喊声升高。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Hold the angled borders and eye lines. Open the mouths wider, let the hatching follow the cheeks, then spill blue, orange and green light up from the lower edge. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@326–335（含首尾）。@326–333 推高张口幅度，@334–335 各格从下方提亮。色光限于本格，保留瞳孔和墨线。 主色参考 #ffddaa、#000000、#442211。

## Shot #08（0:14.00–0:15.21 / `@336–@364` / 1.21s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_008.jpg` ｜ 首帧 `shots/shot_008_first.jpg` ｜ 尾帧 `shots/shot_008_last.jpg`
- **实测色板**：#ff8822, #eeffaa, #ff9922, #ffffdd, #ff7711 ｜ 重复帧率 `0%` ｜ 平坦度 `33%`
- **画面客观描述**：水浪、烈焰与旋风覆盖三张脸，人物在各自色流里缩小，斜边逐渐崩解。
- **判定证据**：三种能量由形态不同的手绘边缘、色芯和亮斑组成，墨框逐步断裂。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。由蓝红绿三色下照光托起的极近面部，黑色斜边仍完整。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。水浪、火舌与风旋各自从下方涌起，覆盖人物。把三人迅速拉远，保留三种流体的差异，最后让墨框被亮色侵蚀。音效取自原片，呐喊转轰鸣。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Drive water, flames and a green vortex upward within separate panels. Pull rapidly away from the figures, preserving each current’s distinct silhouette. Let the bright edges eat into the ink dividers. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@336–364（含首尾）。@336–337 保留脸部，@338 起向上覆盖，@345 人影已缩入色流，@361 侵蚀边线，@363 扭曲，至 @364 保留少量墨块。 主色参考 #ff8822、#eeffaa、#ff9922。

## Shot #09（0:15.21–0:16.88 / `@365–@404` / 1.67s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_009.jpg` ｜ 首帧 `shots/shot_009_first.jpg` ｜ 尾帧 `shots/shot_009_last.jpg`
- **实测色板**：#224488, #225599, #3366aa, #ff6622, #114488 ｜ 重复帧率 `0%` ｜ 平坦度 `61%`
- **画面客观描述**：墨块散开，火流斜冲镜头，蓝色水带从下方接入，绕人物旋成双股。
- **判定证据**：火焰拖尾与飞溅水滴以不同方向的亮色笔触替换，人物轮廓随冲刺拉长。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。黑墨碎屑和三色余光过渡到深蓝天空。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。斜框碎开，红发角色裹着火流从右上掠向左下。火尾退出，水带向上卷起双螺旋，蓝发角色迅速逼近，水花冲向镜头。音效取自原片，连续破空声。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Break the dividers into ink flecks. Send the red figure diagonally from upper right to lower left in fire. Let a water helix climb through the fading trail, rush toward blue and scatter spray at the lens. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@365–404（含首尾）。@365 破框，@367 露天，@380–381 火中面部，@383 火焰铺满。@384 水流接入，@388 双螺旋，@399–403 拉近，@404 碎成水花。 主色参考 #224488、#225599、#3366aa。

## Shot #10（0:16.88–0:18.42 / `@405–@441` / 1.54s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_010.jpg` ｜ 首帧 `shots/shot_010_first.jpg` ｜ 尾帧 `shots/shot_010_last.jpg`
- **实测色板**：#ddeeee, #eeeeee, #eeffff, #ccddee, #ffffff ｜ 重复帧率 `5%` ｜ 平坦度 `47%`
- **画面客观描述**：水花后绿光俯冲，视野转向云面。火从右、水从左、风从上方汇向一点。
- **判定证据**：绿光尖端的速度线、云面色层和三条不同笔触的拖尾构成方向关系。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。深蓝天空中残留水滴，画面上方一点绿光。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。散去近处水滴，让绿色尖光由远及近冲下，带出云面。火从右、水从左上、绿风从顶端同时压向云层同一点。音效取自原片，呼啸与冲击前的短促扫动。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Clear the spray as a green streak dives toward the camera and reveals the cloud deck. Converge fire from the right, water from upper left and wind from overhead at one point. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@405–441（含首尾）。@405–407 水花退去，@408 绿光可辨，@415–419 加速穿场，@420 云层入画，@424 火、@429 水入画，@441 三条路径逼近交点。 主色参考 #ddeeee、#eeeeee、#eeffff。

## Shot #11（0:18.42–0:19.79 / `@442–@474` / 1.38s）

- **Class (`made~`)**: `anim_2d` (2D 动画, `98%`, runner-up `code_render`, by `fused(agent)`)
- **复刻路线：**角色设定图 + Canvas2D/Spine/AE 或 AI 首尾帧
- **参考帧**：三联图 `shots/shot_011.jpg` ｜ 首帧 `shots/shot_011_first.jpg` ｜ 尾帧 `shots/shot_011_last.jpg`
- **实测色板**：#ddeeee, #ccdddd, #ffffff, #eeeeee, #eeffff ｜ 重复帧率 `25%` ｜ 平坦度 `29%`
- **画面客观描述**：四帧黑白冲击图后，三人弹开。圆形云洞露出田野和河道，最后切黑。
- **判定证据**：连续四幅黑白笔触组成冲击瞬间，随后切回绘制云层和清晰的角色色块。
- **首帧图提示词（Image Prompt）**：沿用所给片段的二维动画画风与角色造型，16:9 横构图。黑底白色锐利斩线，三路交汇点为中心。
- **动态视频提示词（Video Prompt 中文）**：保留参考片角色、线条与配色。用四张不同的黑白冲击图强调碰撞。切回高空俯视，三人向外弹开，云洞迅速扩张再缓下来，露出开场田野，最后两帧黑场。音效取自原片，低频爆响后快速收声。无字幕。
- **English Video Prompt**：Match the supplied 2D animation, character designs and palette. Flash four distinct black-and-white impact drawings. Cut overhead as the figures recoil. Open a circular gap in the clouds quickly, ease out over the fields from the opening, and end on two black frames. Keep the corresponding source sound and omit captions.
- **纯代码复刻规格（Code Spec）**：24 fps，@442–474（含首尾）。@442 黑底白斩，@443 白色放射，@444 白底黑墨，@445 黑底白环。@446 回俯视，@449–450 云洞急开，@454 见田野，@472 止，@473–474 全黑。 主色参考 #ddeeee、#ccdddd、#ffffff。
