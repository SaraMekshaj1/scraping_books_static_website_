import os
import re
import requests
from utils.logger import setup_logger

logger= setup_logger()


def clean_filename(name):
    name = re.sub(r'[<>:"/\\|?*]', '', name)
    name = name.replace(" ", "_")
    return name[:80]

def download_images(books, folder="output/images"):
    if not os.path.exists(folder):
        os.makedirs(folder)

    for book in books:
        image_url = book["image_url"]
        title = clean_filename(book["title"])

        filename = f"{title}.jpg"
        path = os.path.join(folder, filename)

        try:
            r = requests.get(image_url, timeout=15)

            if r.status_code == 200:
                with open(path, "wb") as f:
                    f.write(r.content)
            else:
                logger.warning(f"Failed (status {r.status_code}): {title}")

        except Exception as e:
            logger.error(f"Failed downloading: {title}")
