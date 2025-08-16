import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin
import re

# URL of the directory page
BASE_URL = "http://172.17.46.11:50493/images_amc/tree_aug/"

# Root folder to save all ID-based directories
ROOT_DOWNLOAD_DIR = "downloaded_images"

# Create the root download folder if it doesn't exist
os.makedirs(ROOT_DOWNLOAD_DIR, exist_ok=True)

# Regular expression to match filenames like 517938_site.jpg or 517938_tree.jpg
filename_pattern = re.compile(r"(\d+)_((site|tree)\.jpg)", re.IGNORECASE)

def download_images_grouped_by_id(url):
    try:
        # Get the HTML content
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all <a> tags
        links = soup.find_all("a")

        for link in links:
            href = link.get("href")
            if href and filename_pattern.match(href):
                match = filename_pattern.match(href)
                image_id, image_type = match.group(1), match.group(2)

                # Create directory for each image ID
                id_directory = os.path.join(ROOT_DOWNLOAD_DIR, image_id)
                os.makedirs(id_directory, exist_ok=True)

                # Build full image URL and local path
                image_url = urljoin(url, href)
                save_path = os.path.join(id_directory, image_type)

                # Download and save image
                print(f"Downloading {image_url} -> {save_path}")
                img_data = requests.get(image_url).content
                with open(save_path, "wb") as f:
                    f.write(img_data)

        print("All images downloaded and organized by ID.")

    except Exception as e:
        print(f"An error occurred: {e}")

# Run the downloader
if __name__ == "__main__":
    download_images_grouped_by_id(BASE_URL)