import bpy
import base64
import tempfile
import os

def get_image_from_socket(node):
    if not node.inputs or not node.inputs["Image"].is_linked:
        return None

    link = node.inputs["Image"].links[0]
    from_node = link.from_node
    from_socket = link.from_socket

    if hasattr(from_node, "image") and from_node.image:
        return from_node.image

    return None

def blender_image_to_base64(image):
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        tmp_path = tmp.name

    try:
        image.save_render(tmp_path)
        with open(tmp_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")

        return encoded
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

def base64_to_blender_image(base64_data):
    image_data = base64.b64decode(base64_data)
    
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        tmp_path = tmp.name
        tmp.write(image_data)

    try:
        image = bpy.data.images.load(tmp_path)
        return image
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)