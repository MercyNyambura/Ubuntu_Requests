import os
import requests
from urllib.parse import urlparse
import hashlib

def fetch_images():
    try:
        # 1. Prompt user for multiple URLs
        urls = input("Enter image URLs (comma-separated): ").strip().split(",")

        # 2. Create "Fetched_Images" directory if it doesn't exist
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)

        # Keep track of already saved images (by hash)
        saved_hashes = set()

        for url in urls:
            url = url.strip()
            if not url:
                continue

            try:
                response = requests.get(url, stream=True, timeout=10)
                response.raise_for_status()

                # Content-Type must be an image
                content_type = response.headers.get("Content-Type", "")
                if not content_type.startswith("image/"):
                    print(f"Skipping {url} (Not an image).")
                    continue

                # Limit file size (e.g., max 10MB)
                content_length = response.headers.get("Content-Length")
                if content_length and int(content_length) > 10 * 1024 * 1024:
                    print(f"Skipping {url} (File too large).")
                    continue

                # Extract filename or generate one
                parsed_url = urlparse(url)
                filename = os.path.basename(parsed_url.path)
                if not filename:
                    filename = "downloaded_image.jpg"

                save_path = os.path.join(save_dir, filename)

                # Save file content to memory first to check duplicates
                file_bytes = b""
                for chunk in response.iter_content(1024):
                    file_bytes += chunk

                # Check for duplicates using hash
                file_hash = hashlib.md5(file_bytes).hexdigest()
                if file_hash in saved_hashes:
                    print(f"Duplicate detected, skipping {url}")
                    continue
                saved_hashes.add(file_hash)

                # If file already exists, rename to avoid overwriting
                base, ext = os.path.splitext(filename)
                counter = 1
                while os.path.exists(save_path):
                    filename = f"{base}_{counter}{ext}"
                    save_path = os.path.join(save_dir, filename)
                    counter += 1

                # Write file to disk
                with open(save_path, "wb") as file:
                    file.write(file_bytes)

                print(f"Saved: {save_path}")

            except requests.exceptions.RequestException as e:
                print(f"Error fetching {url}: {e}")

    except Exception as e:
        print(f"Unexpected error: {e}")

# Run the function
if __name__ == "__main__":
    fetch_images()
