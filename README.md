# stickman-video-studio

火柴人短视频的项目包仓库。每个视频是一个项目文件夹，配合
[ricksclips-style](https://github.com/zaikaman/ricksclips-style) 套件
（Caesar 的 Cartoon Shorts Kit，MIT）在本地渲染。

## 第一条测试片：projects/didongyi（地动仪）

原创中文脚本，照 Ricks Clips 的格式讲张衡地动仪的故事。
v2（约 36 秒）：配音提速并剪掉气口，配齐音效（球落叮当、两段笑声、
马蹄、低音收尾）和一条拨弦音乐垫；镜头从 6 个加到 13 个，落球改成
蛤蟆嘴特写；场景加了龙头造型、匾额纹样、卷轴水墨和陈设。
脚本、配音、逐词对齐、场景、角色、镜头时间线都已备好，只差本地渲染。

### 你需要做的

1. 装工具（只需一次）：
   - Python 3.10+、Node 18+、ffmpeg（PATH 里能找到）
   - **Blender 4.1.1**（认准这个版本：套件的代码用了旧版渲染引擎名，
     4.2 及以上会直接报错）
   - `pip install Pillow numpy`
2. 拉套件和本仓库：
   ```
   git clone https://github.com/zaikaman/ricksclips-style.git
   git clone https://github.com/cheng521314/stickman-video-studio.git
   ```
   把本仓库的 `projects/didongyi` 整个文件夹复制进套件的 `projects/` 里，
   再把本仓库的 `patches/stage.py` 覆盖到套件的 `blender/cinematic/stage.py`
   （修 Blender 4.1 下角色卡片透明失效、人物贴黑方块的 bug，必须覆盖）。
3. 放音频文件：下载音频包 zip 并解压到 `projects/didongyi/`，
   解压后应有 `Raw/elevenlabs-narration.mp3` 和 `sfx/` 文件夹：
   https://muse.ai/files/1369443919593739/1149152814182292/0qco1gp7qljmkwncny6foygv/didongyi-audio-v2.zip
   （链接 2026-12-03 23:31 到期，过期找 Orion 重发。v1 的旧配音文件
   会被覆盖；套件文件夹里的旧 Raw 渲染缓存建议删掉再渲。）
4. 在套件根目录依次运行：
   ```
   cd projects/didongyi && python prepare_audio.py && cd ../..
   python blender/cinematic/render.py projects/didongyi review
   python blender/cinematic/render.py projects/didongyi proxy
   python blender/cinematic/render.py projects/didongyi final
   python blender/cinematic/render.py projects/didongyi encode
   ```
   review 先出检查图，proxy 是低清预览，final 全质量渲染，encode 合成成片。
5. 把 review 检查图或成片发回给 Orion 验。

### 已知事项

- timeline.py 里内嵌了 pose_actor / walk_actor 两个辅助函数：当前套件的
  render.py 没有把 performance.py 接进渲染管线，示例工程原样跑也会报错，
  内嵌是绕过办法，不要删。
- 每个镜头的相机关键帧必须铺满该镜头时长（首帧 0、末帧等于下一镜头起点），
  改镜头时注意保持。

## 素材署名

笑声素材：lonemonk “approx-800 laughter”（Wikimedia Commons，CC BY 3.0）。
其余音效与音乐为本项目合成生成。
