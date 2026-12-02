# BDX 图集节点 / BDX Atlas Nodes

包含 `BDXLoadAtlas`（读取原图集）、`BDXCropAtlas`（裁剪标记区域）和 `BDXSaveAtlas`（贴回并导出 PNG）。

1. [下载 __init__.py](https://raw.githubusercontent.com/gamechao/ModStudio/main/custom_nodes/browndust_atlas/__init__.py)（右键另存为，保留文件名）。
2. 保存到运行工作流的 ComfyUI 主目录下的 `custom_nodes/browndust_atlas/__init__.py`。
3. 重启 ComfyUI 并刷新网页，在节点菜单的 `BrownDustX/Atlas` 分类下查找。

这三个节点使用 ComfyUI 已有的 PyTorch、NumPy 和 Pillow。生成模型及其他自定义节点按工作流准备。

Download `__init__.py`, save it to `ComfyUI/custom_nodes/browndust_atlas/__init__.py`, then restart ComfyUI and refresh the browser. Find the nodes under `BrownDustX/Atlas`.
