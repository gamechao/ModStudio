"""Local atlas editing: exact original alpha and unselected bytes are retained."""
import os
import hashlib
import json
import time
import numpy as np
import torch
from PIL import Image, ImageFilter, PngImagePlugin
import folder_paths


class BDXLoadAtlas:
    @classmethod
    def INPUT_TYPES(cls):
        files = folder_paths.get_filename_list("input") if "input" in folder_paths.folder_names_and_paths else []
        if not files:
            root = folder_paths.get_input_directory()
            files = [os.path.relpath(os.path.join(p, f), root).replace("\\", "/") for p, _, fs in os.walk(root) for f in fs if f.lower().endswith(".png")]
        return {"required": {"image": (sorted(files), {"image_upload": True})}}
    RETURN_TYPES = ("IMAGE", "BDX_ATLAS")
    RETURN_NAMES = ("original_rgb", "original_atlas")
    FUNCTION = "load"
    CATEGORY = "BrownDustX/Atlas"
    @classmethod
    def IS_CHANGED(cls, image):
        with open(folder_paths.get_annotated_filepath(image), "rb") as stream:
            return hashlib.sha256(stream.read()).hexdigest()
    @classmethod
    def VALIDATE_INPUTS(cls, image):
        return True if folder_paths.exists_annotated_filepath(image) else "Original PNG not found: " + image
    def load(self, image):
        path = folder_paths.get_annotated_filepath(image)
        with Image.open(path) as source:
            if source.format != "PNG":
                raise ValueError("Load the original exported PNG, not a mask-editor copy or JPEG.")
            rgba = np.asarray(source.convert("RGBA"), dtype=np.uint8).copy()
        context = {"rgba": rgba, "filename": os.path.basename(path), "source": path}
        return torch.from_numpy(rgba[None, ..., :3].astype(np.float32) / 255), context


def prepare_crop(context, marked_mask, mode="painted_on_original", padding=16, resolution=768):
    rgba = context["rgba"]
    mask = marked_mask.detach().cpu().numpy()
    if mask.ndim != 3 or mask.shape[0] != 1 or mask.shape[1:] != rgba.shape[:2]:
        raise ValueError("Mask must match the original atlas dimensions; load the same PNG in both input nodes.")
    mask = np.clip(mask[0], 0, 1)
    alpha = rgba[..., 3].astype(np.float32) / 255
    if mode == "painted_on_original":
        # LoadImage returns 1-alpha; remove the untouched original transparency.
        difference = mask - (1 - alpha)
        mask = np.where(difference > 0.0001, np.clip(difference / np.maximum(alpha, 1/255), 0, 1), 0)
    mask = np.where(alpha > 0, mask, 0).astype(np.float32)
    ys, xs = np.nonzero(mask > 0)
    if not len(xs):
        raise ValueError("No painted region. Right-click the marking LoadImage node, open Mask Editor, paint the part and save to the node. Original transparent background is excluded automatically.")
    height, width = rgba.shape[:2]
    x0, y0 = max(0, int(xs.min())-padding), max(0, int(ys.min())-padding)
    x1, y1 = min(width, int(xs.max())+1+padding), min(height, int(ys.max())+1+padding)
    crop_w, crop_h = x1-x0, y1-y0
    factor = resolution / max(crop_w, crop_h)
    scaled_w, scaled_h = max(1, round(crop_w*factor)), max(1, round(crop_h*factor))
    tile_w, tile_h = max(64, (scaled_w+15)//16*16), max(64, (scaled_h+15)//16*16)
    offset_x, offset_y = (tile_w-scaled_w)//2, (tile_h-scaled_h)//2
    crop = rgba[y0:y1, x0:x1]
    # Neutral background only in the generation crop; original PNG is never flattened.
    a = crop[..., 3:4].astype(np.float32)/255
    rgb = np.rint(crop[..., :3]*a + 127*(1-a)).astype(np.uint8)
    resized = Image.fromarray(rgb).resize((scaled_w,scaled_h), Image.Resampling.LANCZOS)
    tile = Image.new("RGB", (tile_w,tile_h),(127,127,127)); tile.paste(resized,(offset_x,offset_y))
    cropped_mask = Image.fromarray(mask[y0:y1,x0:x1],mode="F").resize((scaled_w,scaled_h),Image.Resampling.BILINEAR)
    tile_mask = np.zeros((tile_h,tile_w),np.float32)
    tile_mask[offset_y:offset_y+scaled_h,offset_x:offset_x+scaled_w] = np.asarray(cropped_mask)
    plan = dict(context, mask=mask, bbox=(x0,y0,x1,y1), tile=(tile_w,tile_h), inner=(offset_x,offset_y,scaled_w,scaled_h))
    return torch.from_numpy(np.asarray(tile).copy()[None].astype(np.float32)/255), torch.from_numpy(tile_mask[None]), plan


class BDXCropAtlas:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"original_atlas": ("BDX_ATLAS",), "marked_mask": ("MASK",), "mask_mode": (["painted_on_original", "separate_white_mask"],), "padding": ("INT", {"default":16,"min":0,"max":256}), "resolution": ("INT", {"default":768,"min":256,"max":1536,"step":16})}}
    RETURN_TYPES = ("IMAGE", "MASK", "BDX_EDIT_PLAN")
    RETURN_NAMES = ("crop_rgb", "crop_mask", "restore_plan")
    FUNCTION = "crop"
    CATEGORY = "BrownDustX/Atlas"
    def crop(self, original_atlas, marked_mask, mask_mode, padding, resolution):
        return prepare_crop(original_atlas,marked_mask,mask_mode,padding,resolution)


def restore_pixels(plan, generated):
    pixels = generated.detach().cpu().numpy()
    if pixels.ndim != 4 or pixels.shape[0] != 1 or pixels.shape[-1] < 3:
        raise ValueError("One generated RGB image is required.")
    tile_w,tile_h = plan["tile"]
    if pixels.shape[1:3] != (tile_h,tile_w):
        raise ValueError("Generated crop size changed. Keep sampler/decode dimensions unchanged.")
    ox,oy,sw,sh = plan["inner"]
    tile = np.rint(np.clip(pixels[0,oy:oy+sh,ox:ox+sw,:3],0,1)*255).astype(np.uint8)
    x0,y0,x1,y1 = plan["bbox"]
    patch = np.asarray(Image.fromarray(tile).resize((x1-x0,y1-y0),Image.Resampling.LANCZOS)).astype(np.float32)
    result = plan["rgba"].copy()
    weight = plan["mask"][y0:y1,x0:x1,None]
    original = result[y0:y1,x0:x1,:3]
    blended = np.rint(original.astype(np.float32)*(1-weight)+patch*weight).clip(0,255).astype(np.uint8)
    selected = weight[...,0] > 0
    original[selected] = blended[selected]
    # Alpha, transparent RGB and every unselected pixel come from the untouched byte array.
    return result


class BDXSaveAtlas:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"generated_crop": ("IMAGE",), "restore_plan": ("BDX_EDIT_PLAN",), "output_prefix": ("STRING", {"default":"BDX_MOD"})}, "hidden":{"prompt":"PROMPT","extra_pnginfo":"EXTRA_PNGINFO"}}
    RETURN_TYPES = ()
    OUTPUT_NODE = True
    FUNCTION = "save"
    CATEGORY = "BrownDustX/Atlas"
    def save(self, generated_crop, restore_plan, output_prefix, prompt=None, extra_pnginfo=None):
        result = restore_pixels(restore_plan,generated_crop)
        base = os.path.splitext(restore_plan["filename"])[0]
        folder, _, counter, subfolder, _ = folder_paths.get_save_image_path(output_prefix + "/" + base, folder_paths.get_output_directory(),result.shape[1],result.shape[0])
        # Each run gets a directory; the actual PNG keeps the exact original filename.
        while True:
            run_folder = os.path.join(folder,base+"_"+str(counter).zfill(5))
            try: os.mkdir(run_folder); break
            except FileExistsError: counter += 1
        file = restore_plan["filename"]
        metadata = PngImagePlugin.PngInfo()
        if prompt is not None: metadata.add_text("prompt",json.dumps(prompt))
        if extra_pnginfo and "workflow" in extra_pnginfo: metadata.add_text("workflow",json.dumps(extra_pnginfo["workflow"]))
        Image.fromarray(result,"RGBA").save(os.path.join(run_folder,file),pnginfo=metadata)
        report = {"width":result.shape[1],"height":result.shape[0],"alpha_equal":bool(np.array_equal(result[...,3],restore_plan["rgba"][...,3])),"unselected_rgba_equal":bool(np.array_equal(result[restore_plan["mask"]==0],restore_plan["rgba"][restore_plan["mask"]==0])),"bbox":restore_plan["bbox"],"source":restore_plan["source"]}
        with open(os.path.join(run_folder,"verification.json"),"w",encoding="utf-8") as stream: json.dump(report,stream,ensure_ascii=False,indent=2)
        return {"ui":{"images":[{"filename":file,"subfolder":os.path.join(subfolder,os.path.basename(run_folder)).replace("\\","/"),"type":"output"}]}}


NODE_CLASS_MAPPINGS = {"BDXLoadAtlas":BDXLoadAtlas,"BDXCropAtlas":BDXCropAtlas,"BDXSaveAtlas":BDXSaveAtlas}
NODE_DISPLAY_NAME_MAPPINGS = {"BDXLoadAtlas":"BDX 原图与透明通道保护", "BDXCropAtlas":"BDX 标记区域裁剪", "BDXSaveAtlas":"BDX 原坐标贴回与 PNG 导出"}
