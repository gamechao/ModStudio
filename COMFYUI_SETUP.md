# ComfyUI 节点、工作流与模型配置说明 / ComfyUI Setup Guide (v1.2.1)

本说明列出 ModStudio v1.2.1 本地 AI 功能所需的全部 ComfyUI 节点、工作流与模型文件名，避免出现缺节点（红框/缺失 `class_type`）问题。所有本地自研节点和导出脚本均已随本仓库及发布包一起提供，**不会要求额外向作者索取文件**。

---

## 1. 核心批量重绘 & 画笔局部精修（Qwen Image 2.1）

ModStudio v1.2.1 的批量拆组重绘队列（双路 / 第 3 路参考图直传）与画笔局部精修**全部使用 ComfyUI 官方内置节点**，不需要安装任何私有第三方节点：

- **节点要求**：请将本地 ComfyUI 更新至支持 `TextEncodeQwenImage21` 和 `QwenImage21Cache` 的较新版本（内置于 `comfy_extras/nodes_qwen.py`）。
- **参考工作流文件**：
  - 程序内置：`ModStudio/SpineViewer/CharacterRedraw_Qwen_api.json`
  - 仓库独立预览版（可直接拖入 ComfyUI 检查）：[workflows/CharacterRedraw_Qwen_api.json](workflows/CharacterRedraw_Qwen_api.json)
- **模型文件放置位置**（需与工作流中的文件名一致，或在工作流 JSON 中改为您本地的对应文件名）：
  - `ComfyUI/models/diffusion_models/qwen_image_2.1_bf16.safetensors`
  - `ComfyUI/models/text_encoders/qwen3vl_8b_int8_convrot.safetensors`
  - `ComfyUI/models/vae/qwen_image_2.1_vae_bf16.safetensors`
  - `ComfyUI/models/loras/qwen_image_2.1_turbo_lora_hifi_T8_r768_v002.safetensors`

---

## 2. ImageSR 2.0 原尺寸高清修复（x1，可选功能）

仅当您点击编辑器的 **`ImageSR 2.0 高清修复 (x1)`** 时才需要以下节点与模型（不影响常规批量重绘和去亮边）：

- **开源自定义节点**：[Comfyui-Kandinsky-ImageSR-2.0-T8](https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8)（提供 `KandinskyImageSR2Upscale` 节点）
  ```bash
  cd ComfyUI/custom_nodes
  git clone https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8.git
  ```
- **所需模型文件**：
  - `ComfyUI/models/diffusion_models/Kandinsky-ImageSR-2.0-BF16-x1x2x4-single.safetensors`
  - `ComfyUI/models/diffusion_models/Kandinsky-ImageSR-2.0-quantized/Kandinsky-ImageSR-2.0-INT8-ConvRot.safetensors`（可选 INT8 加速；也可在界面关闭 INT8 改用原生 BF16）

---

## 3. BDX 独立图集节点（`browndust_atlas`，已随仓库与压缩包附带）

如果您手动在 ComfyUI 中打开旧版图集工作流并提示缺少 `BDXLoadAtlas`、`BDXCropAtlas` 或 `BDXSaveAtlas`：

- 节点源码已直接附带在仓库的 [custom_nodes/browndust_atlas/](custom_nodes/browndust_atlas/)（以及 v1.2.1 更新包的 `custom_nodes/browndust_atlas/`）中。
- 将整个 `browndust_atlas` 文件夹复制到 `ComfyUI/custom_nodes/browndust_atlas/` 后重启 ComfyUI 即可。
- 注：ModStudio v1.2.1 程序本身在提交 Qwen 2.1 重绘时会自动将输入切换为官方 `LoadImage` 节点，即使未装 `browndust_atlas` 也可正常运行内置重绘流程。

---

## 4. 游戏原版素材导出脚本（已内置，免配 Python）

`制作版本 → 批量导出游戏原版素材` 所需的全部 Python 脚本（`OriginalAssetExport/*.py`）、独立 Python 运行时及依赖库均已完整打包在 `ModStudio/SpineViewer/OriginalAssetExport/` 中，解压覆盖即可直接使用，无需额外安装本机 Python 环境。

---

## English Summary

- **Batch Reskin & Brush Local Repair (Qwen 2.1)**: Uses **100% built-in ComfyUI nodes** (`TextEncodeQwenImage21`, `QwenImage21Cache`, `LoadImage`, `LoadImageMask`, `SetLatentNoiseMask`, etc.). Update ComfyUI to a build supporting Qwen Image 2.1 and place the 4 model files listed in Section 1 into `ComfyUI/models/`. A standalone copy of the workflow is available at [workflows/CharacterRedraw_Qwen_api.json](workflows/CharacterRedraw_Qwen_api.json).
- **Kandinsky ImageSR 2.0 (`x1`, optional)**: Install [Comfyui-Kandinsky-ImageSR-2.0-T8](https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8) into `ComfyUI/custom_nodes/` and place the Kandinsky ImageSR 2.0 model files from Section 2.
- **BDX Atlas Nodes (`browndust_atlas`)**: Bundled in both [custom_nodes/browndust_atlas/](custom_nodes/browndust_atlas/) and the v1.2.1 update ZIP for legacy/manual atlas workflows.
- **Original Asset Export**: All scripts and runtime dependencies are self-contained inside `ModStudio/SpineViewer/OriginalAssetExport/`.
