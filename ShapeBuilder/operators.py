import bpy
from . import builder

class SIMPLE_OT_AddShape(bpy.types.Operator):
    bl_idname = "simple.add_shape"
    bl_label = "Add Shape"
    
    def execute(self, context):
        shape = context.scene.simple_settings.shape
        
        if shape == 'CUBE':
            builder.add_cube()
        elif shape == 'SPHERE':
            builder.add_uv_sphere()
        elif shape == 'CONE':
            builder.add_cone()
            
        return {'FINISHED'}
            
    