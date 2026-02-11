import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from config import BASE_URL, HEADERS, RATING_MAP
from utils.logger import setup_logger
from utils.retry import get_with_retry


logger=setup_logger()
session = requests.Session()
session.headers.update(HEADERS)

def get_category_from_product_page(product_url):
    try:
        r=get_with_retry(session, product_url)
        if not r:
            return "Unknown"
        
        soup = BeautifulSoup(r.text, "lxml")

        breadcrumb = soup.select("ul.breadcrumb li a")
        if len(breadcrumb) >= 3:
            return breadcrumb[2].text.strip()
        return "Unknown"

    except requests.RequestException:
        return "Unknown"

def scrape_books():
    all_data = []
    page = 1
    fail_count = 0
    MAX_FAILS = 5 
    total_start = time.time()

    while True:
        page_start = time.time()

        url = f"{BASE_URL}catalogue/page-{page}.html"
        
        response = get_with_retry(session, url)
        if not response:
            fail_count+=1
            logger.warning(f"Skipping page {page} (request failed)")

            if fail_count >= MAX_FAILS:
                logger.info("Stopping: too many consecutive failures (end of pagination)")
                break 
            page+=1
            continue

        if response.status_code == 404:
            break

        soup = BeautifulSoup(response.text, "lxml")
        books = soup.select("article.product_pod")

        if not books:
            logger.info("No books found . End research. ")
            break

        for book in books:
            a = book.h3.a
            title = a["title"]

            price_text = book.select_one("p.price_color").text
            price = float("".join(c for c in price_text if c.isdigit() or c == "."))

            availability_text = book.select_one("p.instock").text.strip()
            availability = "In stock" if "In stock" in availability_text else "Out of stock"

            rating_text = book.select_one("p.star-rating")["class"][1]
            rating = RATING_MAP[rating_text]

            href = a["href"]
            product_url = urljoin(url, href)

            category = get_category_from_product_page(product_url)

            image_rel = book.select_one("img")["src"]
            image_url = urljoin(url, image_rel)

            all_data.append({
                "title": title,
                "price": price,
                "rating": rating,
                "availability": availability,
                "category": category,
                "product_url": product_url,
                "image_url": image_url
            })

        page_time = time.time() - page_start
        msg=f" Page {page} | {len(books)} books | {page_time:.2f}s"
        logger.info(msg)
        print(msg)

        page += 1
        time.sleep(0.2)

    total_time = time.time() - total_start
    logger.info(f"\n Total books: {len(all_data)}")
    logger.info(f" Total time: {total_time:.2f}s")

    return all_data
