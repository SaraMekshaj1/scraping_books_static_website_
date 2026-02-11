import pandas as pd
import os

def generate_report(csv_path="output/books.csv", images_folder="output/images"):
    if not os.path.exists(csv_path) or os.path.getsize(csv_path) == 0:
        print("Report skipped: CSV is empty")
        return None
    
    df = pd.read_csv(csv_path)
    
    if df.empty:
        print("Report skipped: no data scraped")
        return None

    total_books = len(df)
    missing_categories = df["category"].isnull().sum()
    missing_prices = df["price"].isnull().sum()

    downloaded_images = len(os.listdir(images_folder)) if os.path.exists(images_folder) else 0

    report = {
        "total_books_scraped": total_books,
        "missing_categories": missing_categories,
        "missing_prices": missing_prices,
        "images_downloaded": downloaded_images
    }

    report_df = pd.DataFrame([report])
    report_df.to_csv("output/report.csv", index=False)

    return report
