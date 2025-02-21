import requests

def test_endpoint():
    """Manual test for image generation endpoint"""
    url = "http://localhost:8000/generate-image"
    response = requests.post(
        url,
        json={"prompt": "test"}
    )
    
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Image ID: {data['image_id']}")
        print("Image Data: [base64 string]" if data['image_data'] else "No image data")
    else:
        print(f"Error: {response.text}")

if __name__ == "__main__":
    test_endpoint()