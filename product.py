import random
import sqlite3

# Sample Data Lists for Random Product Generation
categories = [
    "Grocery",
    "Beverages",
    "Dairy",
    "Snacks & Biscuits",
    "Personal Care",
    "Bakery",
    "Household",
    "Frozen Foods",
]

brands = [
    "Highland",
    "Anchor",
    "Munchee",
    "Maliban",
    "Elephant House",
    "Coca-Cola",
    "Nestle",
    "Sunlight",
    "Prima",
    "Signal",
    "Knorr",
    "Harischandra",
    "CBL",
    "Dilmah",
]

items = [
    ("Milk Powder 400g", 1050.0, 1250.0),
    ("Cream Cracker 190g", 220.0, 260.0),
    ("Chocolate Biscuits 100g", 150.0, 200.0),
    ("Tea Bags 100s", 450.0, 650.0),
    ("Soft Drink 1.5L", 380.0, 480.0),
    ("Washing Powder 1kg", 600.0, 850.0),
    ("Soap 100g", 110.0, 160.0),
    ("Toothpaste 120g", 250.0, 320.0),
    ("Wheat Flour 1kg", 240.0, 300.0),
    ("Noodles 400g", 280.0, 350.0),
    ("Soya Meat 90g", 120.0, 180.0),
    ("Butter 200g", 750.0, 950.0),
    ("Cheese 200g", 850.0, 1100.0),
    ("Jam 300g", 420.0, 580.0),
    ("Sauce 400g", 390.0, 520.0),
]


def seed_database():
    try:
        # Connect to existing shop_system.db
        conn = sqlite3.connect("shop_system.db")
        cursor = conn.cursor()

        # 1. Insert Categories
        for cat in categories:
            cursor.execute(
                "INSERT OR IGNORE INTO categories (name) VALUES (?)", (cat,)
            )

        conn.commit()

        # Fetch Category IDs
        cursor.execute("SELECT id, name FROM categories")
        cat_map = {name: id for id, name in cursor.fetchall()}

        # 2. Generate 100 Products
        products_added = 0
        starting_barcode = 2001

        for i in range(100):
            barcode = str(starting_barcode + i)
            brand = random.choice(brands)
            item_name, min_p, max_p = random.choice(items)

            full_name = f"{brand} {item_name} (Batch #{i+1})"
            price = round(random.uniform(min_p, max_p), 2)
            stock = random.randint(10, 150)
            category_id = random.choice(list(cat_map.values()))

            try:
                cursor.execute(
                    """
                    INSERT INTO products (barcode, name, category_id, price, stock)
                    VALUES (?, ?, ?, ?, ?)
                """,
                    (barcode, full_name, category_id, price, stock),
                )
                products_added += 1
            except sqlite3.IntegrityError:
                # Skip if barcode already exists
                continue

        conn.commit()
        conn.close()

        print(
            f"✅ Success! {products_added} products have been inserted into 'shop_system.db'."
        )

    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")


if __name__ == "__main__":
    seed_database()