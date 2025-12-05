import bpy

class SIMPLE_PT_MainPanel(bpy.types.Panel):
    bl_label = "Simple Shape Builder"
    bl_idname = "SIMPLE_PT_main_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Simple'
    
    def draw(self, context):
        layout = self.layout
        settings = context.scene.simple_settings
        
        layout.prop(settings, "shape_type", text="Shape")
        layout.operator("simple.add_shape", text="Create Shape")
        
        # dynamic label
        if settings.shape == 'CUBE':
            layout.label(text="Cube selected")
        elif settings.shape == 'SPHERE':
            layout.label(text="Sphere selected")
        elif settings.shape == 'CONE':
            layout.label(text="Cone selected")

        layout.operator("simple.add_shape")