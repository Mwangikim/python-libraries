# Ubuntu-Inspired Image Fetcher (Multiple URLs Supported)
# "I am because we are"

import os
import requests
from urllib.parse import urlparse, unquote
import uuid

def fetch_images():
    # Prompt user for image URLs
    urls = input("Enter image URLs (separate with spaces): ").strip().split()

    # Directory name
    save_dir = "Fetched_Images"

    # Ensure the directory exists
    os.makedirs(save_dir, exist_ok=True)

    for url in urls:
        try:
            print(f"\n🌍 Fetching: {url}")
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Check if content-type is image
            content_type = response.headers.get('Content-Type', '')
            if not content_type.startswith('image/'):
                print(f"⚠️ Skipped (Content is not an image): {url}")
                continue

            # Extract filename from URL and decode URL-encoded characters
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            filename = unquote(filename)

            # Generate a filename if missing or invalid
            if not filename or "." not in filename:
                ext = content_type.split('/')[-1]
                if ext.lower() not in ['jpeg', 'jpg', 'png', 'gif', 'bmp', 'webp', 'tiff']:
                    ext = 'jpg'  # default extension
                filename = f"image_{uuid.uuid4().hex}.{ext}"

            file_path = os.path.join(save_dir, filename)

            # Handle duplicate filenames by appending a unique suffix
            base, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(file_path):
                filename = f"{base}_{counter}{ext}"
                file_path = os.path.join(save_dir, filename)
                counter += 1

            # Save the image
            with open(file_path, "wb") as f:
                f.write(response.content)

            print(f"✅ Saved: {file_path}")

        except requests.exceptions.MissingSchema:
            print(f"⚠️ Skipped (Invalid URL): {url}")
        except requests.exceptions.ConnectionError:
            print(f"⚠️ Skipped (Connection failed): {url}")
        except requests.exceptions.Timeout:
            print(f"⚠️ Skipped (Timeout): {url}")
        except requests.exceptions.HTTPError as e:
            print(f"⚠️ Skipped (HTTP error {e}): {url}")
        except Exception as e:
            print(f"⚠️ Skipped (Unexpected error {e}): {url}")

if __name__ == "__main__":
    fetch_images()
