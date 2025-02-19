import base64
from io import BytesIO
from PIL import Image
import requests

# FastAPI backend URL (runs locally)
API_URL = "http://127.0.0.1:8000/generate-image"

# Test prompt
TEST_PROMPT = "A futuristic cyberpunk city"

# Send API request
response = requests.post(API_URL, json={"prompt": TEST_PROMPT})

if response.status_code == 200:
    image_data = response.json()["image_data"]
    
    # Decode Base64 image data
    image_bytes = base64.b64decode(image_data)
    image = Image.open(BytesIO(image_bytes))
    
    # Show the generated image
    image.show()
    
    print("✅ Image successfully generated and displayed!")
else:
    print(f"🚨 API request failed: {response.status_code} - {response.text}")