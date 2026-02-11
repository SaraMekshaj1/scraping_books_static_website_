import pandas as pd
from scraper import scrape_books
from image_downloader import download_images
from report import generate_report 
from utils.logger import setup_logger
import os 


SCRAPE_DATA=True
DOWNLOAD_IMAGES=True

def main():
    print("\nBooks Scraper Project Started\n")

    logger = setup_logger()
    os.makedirs("output",exist_ok=True)

    if SCRAPE_DATA:
        print("Starting scraping...")
        logger.info("Starting scraping...")

        data = scrape_books()
        df = pd.DataFrame(data)
        df.to_csv("output/books.csv", index=False)
        print("CSV saved.")
        logger.info("CSV saved")
    
    if DOWNLOAD_IMAGES:
        print("Preparing image download...")
        logger.info("Loading CSV for image download.")

        if SCRAPE_DATA:
            data = df.to_dict("records")
        else:
            df = pd.read_csv("output/books.csv")
            data = df.to_dict("records")

        print("Downloading images...")
        logger.info("Downloading images...")

        download_images(data)
        print("Images downloaded.")
        logger.info("Image download finished.")

    generate_report()
    print("Report generated.")
    logger.info("Report generated.")
    print("\nAll tasks completed successfully.")



if __name__ == "__main__":
    main()
