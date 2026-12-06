
import sqlite3
import csv
import os

# CSV file (keep it in the same folder as this script)
CSV_FILE = "dishu_pizza_house_500_synthetic_reviews.csv"

# Your SQLite database file
DB_FILE = "review_demo.sqlite3"  # Change this to your actual database filename

# Connect to SQLite
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Read CSV
reviews = []

with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        review_text = row["review_text"].strip()

        if review_text:
            reviews.append((6, review_text))

# Insert all reviews
cursor.executemany(
    """
    INSERT INTO review_templates (shop_id, text)
    VALUES (?, ?)
    """,
    reviews
)

# Save changes
conn.commit()

print(f"Successfully inserted {len(reviews)} reviews!")

# Verify insertion
cursor.execute(
    "SELECT COUNT(*) FROM review_templates WHERE shop_id = ?",
    (6,)
)

count = cursor.fetchone()[0]
print(f"Total review templates for shop ID 6: {count}")

# Close connection
conn.close()
