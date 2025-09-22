import os
import requests
from urllib.parse import urlparse

def fetch_image():
    try:
        # 1. Prompt user for URL
        url = input("Enter the URL of the image: ").strip()

        # 2. Create "Fetched_Images" directory if it doesn't exist
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)

        # 3. Send request to fetch image
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raises HTTPError for bad responses

        # 4. Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL doesn't contain a file name
            filename = "downloaded_image.jpg"

        save_path = os.path.join(save_dir, filename)

        # 5. Save image in binary mode
        with open(save_path, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"Image successfully downloaded and saved at: {save_path}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching image: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

# Run the function
if __name__ == "__main__":
    fetch_image()
