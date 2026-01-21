import bpy
from bpy.types import CompositorNode
from bpy.props import StringProperty, EnumProperty
from .image_utils import get_image_from_socket, blender_image_to_base64, base64_to_blender_image
from .generate import generate_nano_banana_image

class NODE_OT_nano_banana_generate(bpy.types.Operator):
    bl_idname = "node.nano_banana_generate"
    bl_label = "Generate"
    
    def execute(self, context):
        node = context.node
        
        if not node or node.bl_idname != 'CompositorNodeNanoBananaImage':
            return {'CANCELLED'}
            
        api_key = node.api_key.strip()
        prompt = node.prompt.strip()
        
        if not api_key or not prompt:
            self.report({'ERROR'}, "API key or prompt is empty.")
            return {'CANCELLED'}
                    
        image = get_image_from_socket(node)
        if not image:
            self.report({'ERROR'}, "No image connected to Image input.")
            return {'CANCELLED'}

        image_b64 = blender_image_to_base64(image)
        
        result = generate_nano_banana_image(
            api_key=api_key,
            prompt=prompt,
            image_base64=image_b64,
            model=node.gemini_model
        )
        
        if "error" in result:
            self.report({'ERROR'}, result["error"])
            print(result)
            return {'CANCELLED'}

        try:
            result_image_b64 = (
                result["candidates"][0]
                ["content"]["parts"][0]["inline_data"]["data"]
            )
            
            result_image = base64_to_blender_image(result_image_b64)
            
            if node.outputs["Image"].is_linked:
                for link in node.outputs["Image"].links:
                    to_node = link.to_node
                    if hasattr(to_node, 'image'):
                        to_node.image = result_image

            self.report({'INFO'}, "Image generated successfully.")
            return {'FINISHED'}
        except Exception as e:
            self.report({'ERROR'}, "Unexpected Gemini response.")
            return {'CANCELLED'}

class CompositorNodeNanoBananaImage(CompositorNode):
    bl_idname = "CompositorNodeNanoBananaImage"
    bl_label = 'Nano Banana'
    
    gemini_model: EnumProperty(
        name="Model",
        items=[
            ("gemini-2.5-flash-image", "Nano Banana", "Optimized for speed and high volume"),
            ("gemini-3-pro-image-preview", "Nano Banana Pro", "Reasoning model for high fidelity"),
        ],
        default="gemini-2.5-flash-image"
    )
    
    api_key: StringProperty(
        name="API Key",
        description="Enter your Gemini API key here",
        default="API Key",
    )
    
    prompt: StringProperty(
        name="Prompt",
        description="Enter your prompt here",
        default="Prompt",
    )

    def init(self, context):
        self.inputs.new("NodeSocketImage", "Image")
        self.outputs.new("NodeSocketImage", "Image")

    def draw_buttons(self, context, layout):
        layout.prop(self, "gemini_model", text="")
        layout.prop(self, "api_key", text="")
        layout.prop(self, "prompt", text="")
        layout.operator("node.nano_banana_generate")
