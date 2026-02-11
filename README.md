Books Scraper Project

This project demonstrates a complete end-to-end data scraping pipeline using Python.

Data source:
[https://books.toscrape.com/](https://books.toscrape.com/)

Features:

* Scrapes all 1000 books across all pages
* Extracts:

  * Title
  * Price
  * Rating
  * Availability
  * Category
  * Product URL
  * Image URL
* Saves structured data to CSV
* Downloads book cover images
* Implements retry logic for stable scraping
* Logs the full scraping process
* Generates a scraping summary report

Project Structure:

* scraper.py → scraping logic
* image_downloader.py → downloads book images
* utils/logger.py → logging system
* utils/retry.py → retry handling for failed requests
* report.py → summary report generation
* config.py → site configuration
* main.py → project entry point

How to run:

pip install -r requirements.txt
python main.py

Outputs:

* output/books.csv
* output/images/
* output/process.log
* output/report.csv
