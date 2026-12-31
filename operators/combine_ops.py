# -*- coding: utf-8 -*-
"""
Quick Retopology v2.2.2 - Combine Operators
負責 Maya 風格無視層級與位移/旋轉/縮放強制合併物件。
"""

import bpy
from ..adapters.bmesh_adapter import combine_objects_maya_style


class COMFY_OT_maya_combine(bpy.types.Operator):
    bl_idname = "comfy_retopo.maya_combine"
    bl_label = "🔗 無視層級強制合併 (Maya Combine)"
    bl_description = (
        "類似 Maya Mesh > Combine：自動穿透所有父子空物件層級，無視位移、旋轉、縮放與負縮放，"
        "原位烘焙世界座標後合併為單一乾淨網格，軸心自動設於模型幾何中心並清理殘留空群組"
    )
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        res = combine_objects_maya_style(
            context,
            pivot_mode='CENTER',
            delete_empty_parents=True,
        )
        if not res["success"]:
            self.report({'WARNING'}, "選取範圍（含子層級）內沒有可合併的 3D 網格物件！")
            return {'CANCELLED'}

        merged_obj = res["merged_obj"]
        extra_notes = []
        if res["removed_empties"] > 0:
            extra_notes.append(f"清理 {res['removed_empties']} 個空群組")
        if res["flipped_count"] > 0:
            extra_notes.append(f"修正 {res['flipped_count']} 個負縮放法線")
        extra_str = f"（{'、'.join(extra_notes)}）" if extra_notes else ""

        self.report(
            {'INFO'},
            f"🔗 已合併 {res['merged_count']} 個網格 ➔ {merged_obj.name} "
            f"({res['total_faces']:,} 面，軸心置中){extra_str}",
        )
        return {'FINISHED'}
