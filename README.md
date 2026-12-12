# ModStudio

ModStudio 是 Windows MOD 管理与图集编辑工具，包含原生 MOD 编辑器，需要与 [BrownDustHelper](https://github.com/gamechao/BrownDustHelper) 配合使用：先用 BrownDustHelper 在游戏内导出素材，再用 ModStudio 导入、预览、编辑和导出 MOD。

ModStudio is a Windows MOD manager and texture atlas editor with a native MOD editor. Use it together with [BrownDustHelper](https://github.com/gamechao/BrownDustHelper): export assets in-game with BrownDustHelper, then import, preview, edit, and export MODs with ModStudio.

本仓库提供二进制程序、使用说明和独立 ComfyUI 节点。ModStudio 程序源码不公开。工具仅供学习、研究和技术交流使用。

This repository distributes binaries, documentation, and standalone ComfyUI nodes. The ModStudio application source is private. The tool is intended for learning, research, and technical exchange.

## 💬 工具 QQ 群 / QQ group

工具交流 QQ 群：**949036810**。

QQ group for tool discussion: **949036810**.

## 下载 / Downloads

- [ModStudio v1.2.1 — 增量更新 / Update ZIP](https://github.com/gamechao/ModStudio/releases/download/v1.2.1/ModStudio-v1.2.1-Update.zip) · [SHA-256](https://github.com/gamechao/ModStudio/releases/download/v1.2.1/SHA256SUMS.txt)
- [ModStudio v1.0.0 — 完整安装包 / Base installation ZIP](https://github.com/gamechao/ModStudio/releases/download/v1.0.0/ModStudio.zip) · [SHA-256](https://github.com/gamechao/ModStudio/releases/download/v1.0.0/SHA256SUMS.txt)
- [配套工具 / Companion tool: BrownDustHelper v1.0.1 — 下载 / Download ZIP](https://github.com/gamechao/BrownDustHelper/releases/download/v1.0.1/BrownDustHelper.zip)

首次安装先解压 v1.0.0，再按 [v1.2.1 发布说明](https://github.com/gamechao/ModStudio/releases/tag/v1.2.1) 覆盖更新；已有 v1.1.0 / v1.1.1 / v1.2.0 可直接覆盖。v1.2.1 在 v1.2.0 全套流程基础上修复了深改浅/改肤色时的潜空间轮廓黑块与强力去亮边暗圈问题，清理全部默认提示词墨绿色偏色，并随包与仓库一并提供完整 ComfyUI 节点、独立工作流与配置说明（[COMFYUI_SETUP.md](COMFYUI_SETUP.md)）。

For a fresh install, extract v1.0.0 first, then apply the [v1.2.1 update](https://github.com/gamechao/ModStudio/releases/tag/v1.2.1). You can also apply it directly over v1.1.0, v1.1.1, or v1.2.0. v1.2.1 builds on v1.2.0 with dilated latent noise masks and bidirectional luminance-aware strong defringe (fixing dark borders on dark-to-bright/skin reskins), color-neutral default recipes, and complete ComfyUI node/workflow setup documentation ([COMFYUI_SETUP.md](COMFYUI_SETUP.md)).

## 视频教程 / Video Tutorials

- [哔哩哔哩 / Bilibili（v1.2.0 新版流程）：【棕色尘埃2】优化 AI 制作 MOD 流程（原版库新建 / 纯提示词 / 第 3 路参考图直传 / 二改全流程）](https://www.bilibili.com/video/BV19iCqzsEZT/)
- [哔哩哔哩 / Bilibili（基础入门）：不懂画画也能改皮肤！棕色尘埃2 AI制作MOD手把手教程](https://www.bilibili.com/video/BV1GHJk6oEix/)
- [YouTube：棕色尘埃2 AI 制作 MOD 手把手教程 / Brown Dust 2 AI MOD Creation Tutorial](https://youtu.be/onkBb0XPOyA)

跟随视频学习两个工具的配合流程：游戏内导出素材，再导入 ModStudio 进行 AI 编辑和 MOD 制作。

Follow the video tutorials to learn how to use both tools together: export assets in-game, then import them into ModStudio for AI editing and MOD creation.

## 安装与启动 / Installation and Startup

| 步骤 / Step | 中文 | English |
|---|---|---|
| 1 | 安装 [Microsoft .NET 8 Desktop Runtime（Windows x64）](https://dotnet.microsoft.com/download/dotnet/8.0)。 | Install the [Microsoft .NET 8 Desktop Runtime for Windows x64](https://dotnet.microsoft.com/download/dotnet/8.0). |
| 2 | 解压 `ModStudio.zip`，保留完整目录，包括 `SpineViewer/Engine/`。 | Extract `ModStudio.zip` and keep the complete directory structure, including `SpineViewer/Engine/`. |
| 3 | 运行 `ModStudio.exe`，选择你的 MOD 目录。 | Run `ModStudio.exe` and select your MOD directory. |

不要只复制主 EXE。编辑器、预览引擎和资源文件需要保留在配套目录中。

Do not copy only the main EXE. Keep the editor, preview engine, and resource files in their accompanying directories.

## 配合使用 / Using Both Tools Together

**BrownDustHelper 游戏内导出 → ModStudio 导入、预览、编辑和导出 MOD。**

**Export in-game with BrownDustHelper → import, preview, edit, and export MODs with ModStudio.**

下方保留界面中的中文按钮名称，括号内为英文释义。

Chinese button labels below match the application UI; English translations are provided for reference.

| 步骤 / Step | 中文 | English |
|---|---|---|
| 1 | 按照 [BrownDustHelper 使用说明](https://github.com/gamechao/BrownDustHelper#readme)安装插件并启动游戏。 | Install the plugin using the [BrownDustHelper instructions](https://github.com/gamechao/BrownDustHelper#readme), then start the game. |
| 2 | 打开角色皮肤展示页，按 **F9** 导出素材。 | Open the character costume display screen and press **F9** to export its assets. |
| 3 | 在下方导出目录中找到对应资源文件夹。 | Find the resource folder under the export directory below. |
| 4 | 在 ModStudio 中点击 **“打开 MOD 编辑器”**，选择 MOD 工作目录。 | In ModStudio, click **“打开 MOD 编辑器” (Open MOD Editor)** and select a MOD working directory. |
| 5 | 使用 **“导入素材制作 MOD”** 或 **“导入游戏导出”**，选择对应资源文件夹。 | Choose **“导入素材制作 MOD” (Create MOD from Assets)** or **“导入游戏导出” (Import Game Export)** and select the resource folder. |
| 6 | 预览素材，修改贴图，保存制作结果并导出 MOD。 | Preview the assets, edit textures, save your work, and export the MOD. |

导出目录位于游戏目录内 / Export directory inside the game directory:

```text
BepInEx/plugins/BrownDustHelper/exports/<batch>/<resource-id>/
```

完整的游戏素材制作流程需要配合使用这两个工具；已有完整本地素材或 MOD 时，也可以直接导入 ModStudio。

Use both tools for the complete in-game export and editing workflow. If you already have complete local assets or MODs, you can import them directly into ModStudio.

ModStudio 管理器支持搜索、类型筛选和 MOD 版本切换。管理器的启用设置须由兼容的游戏 MOD 加载插件读取。**BrownDustHelper 仅负责导出，不负责加载 MOD。** 本包不附带或安装 BrownDustX，也不修改游戏客户端。

The manager supports searching, type filtering, and switching MOD variants. A compatible in-game MOD loader must read its activation settings. **BrownDustHelper exports assets only; it does not load MODs.** This package does not include or install BrownDustX and does not modify the game client.

## 预览与编辑 / Previewing and Editing

通过内置编辑器导入本地素材、预览动画、替换或编辑贴图，并保存、导出制作结果。缺少基础素材时，可使用资源补齐功能，或关联你有权使用的本地骨骼、图集和贴图。

Use the built-in editor to import local assets, preview animations, replace or edit textures, and save or export your work. If base assets are missing, use the asset retrieval feature or associate local skeletons, atlases, and textures that you have the right to use.

保留完整工具目录，避免预览引擎或运行库缺失。修改前请备份素材与 MOD；保存和导出不会自动赋予相关内容的再分发权。

Keep the complete tool directory so the preview engine and runtime dependencies remain available. Back up assets and MODs before editing. Saving or exporting does not grant redistribution rights to the content.

## AI 重绘与 ComfyUI 节点 / AI Redrawing & ComfyUI Nodes

- **完整节点与模型配置清单**：请见 [COMFYUI_SETUP.md](COMFYUI_SETUP.md)（含 Qwen 2.1 内置节点、可选 ImageSR 2.0 节点安装链接与模型路径，避免缺节点报错）。
- **独立 Qwen 2.1 角色重绘工作流**：[workflows/CharacterRedraw_Qwen_api.json](workflows/CharacterRedraw_Qwen_api.json)
- **BDX 独立图集节点**（`BDXLoadAtlas` / `BDXCropAtlas` / `BDXSaveAtlas`）：[custom_nodes/browndust_atlas](custom_nodes/browndust_atlas)

See [COMFYUI_SETUP.md](COMFYUI_SETUP.md) for the complete list of required ComfyUI nodes and model filenames, [workflows/CharacterRedraw_Qwen_api.json](workflows/CharacterRedraw_Qwen_api.json) for the standalone Qwen 2.1 workflow, and [custom_nodes/browndust_atlas](custom_nodes/browndust_atlas) for the BDX atlas nodes.

使用本地 ComfyUI 服务时，请将 ComfyUI 更新至支持 Qwen Image 2.1 的最新版本并放置对应模型；随附 JSON 为工作流配置样例，不包含模型或 API 密钥。

When using a local ComfyUI instance, update ComfyUI to a version supporting Qwen Image 2.1 and install the required models separately. Included JSON files are workflow templates containing no models or API keys.

在编辑器的 **“服务连接”** 中填写自己的服务地址和密钥，再选择或导入重绘方案。密钥保存在本机，请勿公开上传个人连接配置或任务记录。

Enter your own service address and API key in **“服务连接” (Service Connection)**, then select or import a redraw profile. Keys are stored locally. Do not publicly upload personal connection settings or task records.

提交云端生成可能上传贴图、遮罩、参考图和提示词，并产生平台费用。请先确认输入内容的上传权限、模型许可和平台条款。

Cloud generation may upload textures, masks, reference images, and prompts, and may incur service charges. Check your rights to upload the inputs, model licenses, and platform terms before submitting a task.

## 使用说明与许可 / Usage and Licensing

工具及所附组件按相应许可条件使用。软件未经代码签名，游戏更新后仍需检查实际兼容性。

Use the tool and its bundled components under their applicable license terms. The software is not code-signed. Check actual compatibility after game updates.

详见 / See: [使用许可 / License](LICENSE.txt)、[第三方声明 / Third-Party Notice](THIRD_PARTY_NOTICES.md)、[免责声明 / Disclaimer](DISCLAIMER.md)、[隐私说明 / Privacy](PRIVACY.md)。

## ❤️ 支持项目 / Support the Project

如果这些工具对你有帮助，欢迎通过以下链接支持后续开发与维护。

If you find these tools useful, you can support their continued development and maintenance here:

- [Ko-fi](https://ko-fi.com/gamechao)
- [爱发电 / Afdian](https://ifdian.net/a/Gamechao)

## 🧰 社区与相关作品 / Community & Related Projects

- [BD2ModManager — bruhnn](https://github.com/bruhnn/BD2ModManager)  
  该工具的 MOD 预览功能比本项目的 ModStudio 更强大。如果你只需要 MOD 预览，可以优先使用 bruhnn 的工具。  
  This tool offers more powerful MOD preview features than our ModStudio. If you only need MOD previews, consider using bruhnn's tool.

- [BD2 Live2D Viewer — jelosus2](https://jelosus2.github.io/BD2-L2D-Viewer/)  
  用于预览角色动画的网页工具。  
  A web-based viewer for character animations.

- [BDroid_X — Ark-Repoleved](https://github.com/Ark-Repoleved/BDroid_X)  
  Android 平台的 Brown Dust II MOD 管理工具。  
  A Brown Dust II MOD manager for Android.

