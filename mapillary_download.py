import os
import requests
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Mapillary API token from environment variable
MAPILLARY_TOKEN = os.getenv('MAPILLARY_TOKEN')

# Directory to save downloaded images and labels
DATA_DIR = 'data/mapillary'

def download_mapillary_images(bbox=None, city="delhi"):
    if not MAPILLARY_TOKEN:
        print("Mapillary API token not found in .env file. Please add MAPILLARY_TOKEN=<your_token> in .env")
        return

    os.makedirs(DATA_DIR, exist_ok=True)
    headers = {
        'Authorization': f'OAuth {MAPILLARY_TOKEN}'
    }
    # Use provided bbox or default to Delhi or Mumbai
    if bbox is None:
        if city == "delhi":
            bbox = '76.8,28.4,77.4,28.9'  # Delhi bbox (minLon,minLat,maxLon,maxLat)
        elif city == "mumbai":
            bbox = '72.8,18.9,73.0,19.3'  # Mumbai bbox (minLon,minLat,maxLon,maxLat)
        else:
            bbox = '13.4050,52.5200,13.4060,52.5210'  # Default bbox

    url = f'https://graph.mapillary.com/images?fields=id,thumb_1024_url&bbox={bbox}&limit=75'

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f"Failed to fetch images: {response.status_code}")
        return

    data = response.json()
    for image in data.get('data', []):
        image_url = image.get('thumb_1024_url')
        image_id = image.get('id')
        if image_url and image_id:
            image_path = os.path.join(DATA_DIR, f"{city}_{image_id}.jpg")
            if not os.path.exists(image_path):
                img_data = requests.get(image_url).content
                with open(image_path, 'wb') as f:
                    f.write(img_data)
                print(f"Downloaded {image_path}")

if __name__ == '__main__':
    download_mapillary_images(city="delhi")
    download_mapillary_images(city="mumbai")
