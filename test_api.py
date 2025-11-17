"""
Test the Flask API by uploading an image
"""
import requests

# API endpoint
url = "http://localhost:5000/api/search"

# Image file to upload
image_path = "image.jpg"

# Send POST request with image
with open(image_path, 'rb') as img:
    files = {'image': img}
    response = requests.post(url, files=files)

# Print results
print("Status Code:", response.status_code)
print("\nResponse Text:")
print(response.text)  # Show raw text instead of trying to parse JSON

# Try to parse JSON if possible
if response.status_code == 200:
    try:
        print("\nResponse JSON:")
        print(response.json())
    except:
        print("Could not parse as JSON")
