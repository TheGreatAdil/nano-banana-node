import bpy
from .core import NODE_OT_nano_banana_generate, CompositorNodeNanoBananaImage

bl_info = {
    "name": "Nano Banana Node",
    "description": "Adds a Nano Banana node",
    "author": "Adil Anwar",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "Compositor > Add",
    "category": "Compositing",
}

def menu_func(self, context):
    self.layout.operator("node.add_node", text="Nano Banana").type = "CompositorNodeNanoBananaImage"

def register():
    bpy.utils.register_class(NODE_OT_nano_banana_generate)
    bpy.utils.register_class(CompositorNodeNanoBananaImage)
    bpy.types.NODE_MT_add.append(menu_func)

def unregister():
    bpy.types.NODE_MT_add.remove(menu_func)
    bpy.utils.unregister_class(CompositorNodeNanoBananaImage)
    bpy.utils.unregister_class(NODE_OT_nano_banana_generate)


if __name__ == "__main__":
    register()