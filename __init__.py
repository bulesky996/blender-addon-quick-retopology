# -*- coding: utf-8 -*-
"""
Quick Retopology v2.0.0
ComfyUI 電商家具重拓撲神器 - Clean Architecture 模組化重構版
"""

bl_info = {
    "name": "Quick Retopology v2",
    "author": "PONG2.0 (bulesky996)",
    "version": (2, 2, 3),
    "blender": (3, 6, 0),
    "location": "View3D > Sidebar (N面板) > Quick Retopology",
    "description": "Blender 高模一鍵合併、原地貼地、等比尺寸校準與三引擎減面重拓撲插件 (智慧減面 / 純四邊形 / 傳統減面)",
    "doc_url": "https://github.com/bulesky996/blender-addon-quick-retopology",
    "category": "Mesh",
}

import bpy

# 開發期模組熱重載 (Hot Reloading Support)
if "core" in locals():
    import importlib
    from .core import constants, geometry_math, logger, telemetry
    from .adapters import bmesh_adapter, instant_meshes_adapter
    from .properties import retopo_props
    from .operators import combine_ops, alignment_ops, shading_ops, pipeline_op
    from .ui import viewport_ruler, panel

    for _mod in (
        constants, geometry_math, logger, telemetry, core,
        bmesh_adapter, instant_meshes_adapter, adapters,
        retopo_props, properties,
        combine_ops, alignment_ops, shading_ops, pipeline_op, operators,
        viewport_ruler, panel, ui,
    ):
        importlib.reload(_mod)

from .properties import ComfyRetopoProperties
from .operators import OPERATOR_CLASSES
from .ui import UI_CLASSES, init_viewport_ruler, cleanup_viewport_ruler

ALL_CLASSES = [
    ComfyRetopoProperties,
    *OPERATOR_CLASSES,
    *UI_CLASSES,
]


def register():
    """依序註冊屬性群組、運算元與 UI 面板，並啟動視窗標尺繪製回調"""
    for cls in ALL_CLASSES:
        bpy.utils.register_class(cls)

    bpy.types.Scene.comfy_retopo_props = bpy.props.PointerProperty(type=ComfyRetopoProperties)
    init_viewport_ruler()
    print("[Quick Retopology v2.2.3] 模組註冊完成 (可收合介面 + 等比鎖定 + 原地貼地版啟動成功)")


def unregister():
    """反註冊所有類別並清理繪製回調"""
    cleanup_viewport_ruler()

    if hasattr(bpy.types.Scene, "comfy_retopo_props"):
        del bpy.types.Scene.comfy_retopo_props

    for cls in reversed(ALL_CLASSES):
        bpy.utils.unregister_class(cls)

    print("[Quick Retopology v2.0.0] 模組卸載完成")


if __name__ == "__main__":
    register()
