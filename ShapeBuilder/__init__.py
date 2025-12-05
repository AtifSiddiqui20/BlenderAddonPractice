bl_info = {
    "name": "Simple Shape Builder",
    "version": (1,0),
    "blender": (5,0,0),
    "category": "3D View",
    }
    
import bpy

from .properties import ShapeSettings
from .ui import SIMPLE_PT_MainPanel
from .operators import SIMPLE_OT_AddShape

classes = (
    ShapeSettings,
    SIMPLE_PT_MainPanel,
    SIMPLE_OT_AddShape,
)

def register():
    bpy.types.Scene.simple_settings = bpy.props.PointerProperty(type=ShapeSettings)
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

    del bpy.types.Scene.simple_settings
    