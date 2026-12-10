from io import BytesIO
from PIL import Image
from rembg import remove


def process_image(input_bytes):
    input_image = Image.open(BytesIO(input_bytes))
    output_image = remove(input_image)

    output_buffer = BytesIO()
    output_image.save(output_buffer, format="PNG")

    return output_buffer.getvalue()
