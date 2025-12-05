import bpy

class ShapeSettings(bpy.types.PropertyGroup):
    shape: bpy.props.EnumProperty(
        name = "Shape",
        items = [
            ('CUBE', "Cube", ""),
            ('SPHERE', "Sphere", ""),
            ('CONE', "Cone", ""),
        ],
        default = 'CUBE'
    )