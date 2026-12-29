# 水釉 · AQUA GLAZE

**在线体验 / Live demo: https://go.uyoungvision.cn/gh**

<img src="https://glaze.uyoungvision.cn/showcase/qr-gh.png" width="160" alt="扫码体验水釉 / Scan to try AQUA GLAZE">

手机扫码直接玩 / Scan with your phone to try it

把照片涂上一层透明厚芦荟胶 / 液态玻璃的创意滤镜工具。纯前端、本地渲染，照片不会上传到任何服务器。

A creative photo filter that smears a layer of transparent aloe gel / liquid glass over your photo. Pure front-end, rendered locally — your photos never leave your device.

## 预设效果 / Preset Gallery


| 凝露画框 Dew Frame | 流体油画 Fluid Oil |
|---|---|
| ![凝露画框](https://glaze.uyoungvision.cn/showcase/dew-frame.jpg) | ![流体油画](https://glaze.uyoungvision.cn/showcase/fluid-oil.jpg) |

| 琉璃倾泻 Glass Cascade | 半浸水境 Half-Submerged |
|---|---|
| ![琉璃倾泻](https://glaze.uyoungvision.cn/showcase/glass-cascade.jpg) | ![半浸水境](https://glaze.uyoungvision.cn/showcase/half-submerged.jpg) |

原图对比 / Before & After：

![凝露画框对比](https://glaze.uyoungvision.cn/showcase/dew-frame-compare.jpg)

![半浸水境对比](https://glaze.uyoungvision.cn/showcase/half-submerged-compare.jpg)

## 功能 / Features

- **5 套灵感预设**：凝露画框 / 流体油画 / 琉璃倾泻 / 半浸水境 / 自由手绘，一键出片，随机换纹
  Five presets: Dew Frame, Fluid Oil, Glass Cascade, Half-Submerged, Freehand — one tap, shuffle for new textures
- **手指推胶笔刷**：涂抹 / 旋涡 / 擦除，双脊胶痕、慢拖堆厚、快拖拉薄
  Finger-push gel brush: smear / swirl / erase, twin-ridge strokes that pile up when slow and thin out when fast
- **光影调参**：光源方向盘、胶体厚度、折射、光泽、棱镜色散、暗部折光
  Lighting controls: light-direction dial, gel thickness, refraction, gloss, prism dispersion, shadow refraction
- **分享链接**：参数与手绘笔触编码进短链，对方打开自动重演你的作品（不含照片）
  Share links encode parameters and brush strokes; opening one replays your artwork (photo not included)
- **高清导出**：标准 / 高清 / 原图三档，JPEG / PNG，画廊留白、原图对比
  HD export in three sizes, JPEG/PNG, gallery frame and before/after compare
- 移动端原生 App 级体验：换图抽屉、单手操作舱、双指缩放、微信长按存图
  Native-app-grade mobile UX: photo drawer, one-hand control deck, pinch zoom, long-press save in WeChat

## 技术 / Tech

- 原生 HTML/CSS/JS + WebGL2，零框架、零构建、零外部运行时依赖
  Vanilla HTML/CSS/JS + WebGL2. No framework, no build step, no external runtime dependencies
- 双场系统（高度场 + 位移场，ping-pong FBO），fragment 按高度梯度算法线，Blinn-Phong 高光 + Fresnel + RGB 色散
  Dual-field system (height + displacement, ping-pong FBOs), normals from height gradient, Blinn-Phong specular + Fresnel + RGB dispersion
- 未涂抹区原图 100% 清晰；浮点 FBO 逐档降级兼容老设备
  Untouched areas stay 100% sharp; float FBOs degrade gracefully on older devices

## 运行 / Run

直接用浏览器打开 `index.html` 即可（单文件自包含）。部署版把示例图拆到 `assets/` 提速，并用 `serve.py` 提供 gzip 与分享短链接口（可选）。

Just open `index.html` in a browser (self-contained single file). The deployed version splits sample images into `assets/` for speed and uses `serve.py` for gzip and the share-link API (optional).

## AI 调参提示词 / AI Prompt

想用 AI 生图复刻这种质感，或让 AI 帮你调参数？见 [PROMPT.md](PROMPT.md)（中英文）。

Want to recreate this look with AI image generation, or have an AI tune the parameters for you? See [PROMPT.md](PROMPT.md) (Chinese & English).

## 署名 / Credit

水釉 · AQUA GLAZE · Uyoung


## 许可证 / License

MIT © Uyoung 
