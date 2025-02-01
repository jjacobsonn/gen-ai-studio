import base64
from io import BytesIO
from uuid import uuid4
from PIL import Image
import grpc
import image_pb2
import image_pb2_grpc
from app.models.schemas import ImageResponse

def create_placeholder_image() -> str:
    """Generates a placeholder image and returns it as a base64-encoded string."""
    img = Image.new("RGB", (512, 512), (255, 0, 0))  # Red placeholder
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def send_prompt_to_moon(prompt: str) -> bytes:
    """Sends a prompt to Moon's gRPC server and retrieves the generated image."""
    channel = grpc.insecure_channel('127.0.0.1:5005')
    stub = image_pb2_grpc.ImageServerStub(channel)
    
    image_req = image_pb2.FluxImage(name="fluxImage", type="png", dimension=[512, 512], data=b"")
    response = stub.setImage(image_req)

    # This function will later return real image data
    return b""

def generate_image(prompt: str) -> ImageResponse:
    """Generates an image from a given prompt. Uses a placeholder for now."""
    image_data = create_placeholder_image()  # Swap with send_prompt_to_moon(prompt) later
    image_id = str(uuid4())
    return ImageResponse(image_id=image_id, image_data=image_data)
