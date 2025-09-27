import os
import requests
from zipfile import ZipFile
from io import BytesIO

def download_and_extract_zip(url, extract_to='.'):
    response = requests.get(url)
    if response.status_code == 200:
        with ZipFile(BytesIO(response.content)) as zip_ref:
            zip_ref.extractall(extract_to)
        print(f"Downloaded and extracted dataset to {extract_to}")
    else:
        print(f"Failed to download dataset from {url}")

if __name__ == "__main__":
    # Alternative pothole dataset URL (public dataset)
    dataset_url = "https://github.com/ashishpatel26/Pothole-Dataset/archive/refs/heads/master.zip"
    target_folder = "data/images"
    os.makedirs(target_folder, exist_ok=True)
    download_and_extract_zip(dataset_url, target_folder)
