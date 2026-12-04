import hashlib
import os
import sqlite3
from datetime import datetime
import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont
from tkinter import messagebox, ttk

# Set CustomTkinter Theme & Color Palette
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class DatabaseManager:

    def __init__(self, db_name="shop_system.db"):
        self.db_name = db_name
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    full_name TEXT NOT NULL,
                    role TEXT NOT NULL
                )
            """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS categories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL
                )
            """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    barcode TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    category_id INTEGER,
                    price REAL NOT NULL,
                    stock INTEGER NOT NULL,
                    FOREIGN KEY(category_id) REFERENCES categories(id)
                )
            """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS sales (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    total_amount REAL NOT NULL,
                    date_time TEXT NOT NULL,
                    cashier TEXT NOT NULL
                )
            """
            )
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS sale_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sale_id INTEGER,
                    product_id INTEGER,
                    quantity INTEGER,
                    subtotal REAL,
                    FOREIGN KEY(sale_id) REFERENCES sales(id),
                    FOREIGN KEY(product_id) REFERENCES products(id)
                )
            """
            )

            # Default Admin Account
            cursor.execute(
                "SELECT * FROM users WHERE username = ?", ("admin",)
            )
            if not cursor.fetchone():
                hashed_pw = hashlib.sha256("admin123".encode()).hexdigest()
                cursor.execute(
                    "INSERT INTO users (username, password, full_name, role) VALUES (?, ?, ?, ?)",
                    ("admin", hashed_pw, "System Administrator", "Admin"),
                )
            conn.commit()


class AuthManager:

    def __init__(self, db):
        self.db = db

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def login(self, username, password):
        hashed = self.hash_password(password)
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, username, full_name, role FROM users WHERE username = ? AND password = ?",
                (username, hashed),
            )
            return cursor.fetchone()

    def register_user(self, username, password, full_name, role="Cashier"):
        hashed = self.hash_password(password)
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO users (username, password, full_name, role) VALUES (?, ?, ?, ?)",
                    (username, hashed, full_name, role),
                )
                conn.commit()
                return True, "User registered successfully!"
        except sqlite3.IntegrityError:
            return False, "Username already exists!"


class ModernShopApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("SmartShop POS - Modern Management Suite")
        self.geometry("1300x820")
        self.minsize(1024, 650)

        self.db = DatabaseManager()
        self.auth = AuthManager(self.db)
        self.current_user = None

        self.configure_treeview_style()

        self.container = ctk.CTkFrame(self, corner_radius=0)
        self.container.pack(fill="both", expand=True)

        self.show_login_frame()

    def configure_treeview_style(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#2b2b2b",
            foreground="white",
            rowheight=32,
            fieldbackground="#2b2b2b",
            bordercolor="#333333",
            borderwidth=0,
            font=("Segoe UI", 11),
        )
        style.map("Treeview", background=[("selected", "#1F6AA5")])
        style.configure(
            "Treeview.Heading",
            background="#1a1a1a",
            foreground="white",
            relief="flat",
            font=("Segoe UI", 11, "bold"),
        )

    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    # ================= AUTH SECTION =================
    def show_login_frame(self):
        self.clear_container()

        login_frame = ctk.CTkFrame(
            self.container,
            corner_radius=20,
            border_width=1,
            border_color="#333",
        )
        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            login_frame, text="🛒 SmartShop POS", font=("Segoe UI", 28, "bold")
        ).pack(pady=(35, 5), padx=50)
        ctk.CTkLabel(
            login_frame,
            text="Enter your credentials to access the system",
            text_color="gray",
            font=("Segoe UI", 12),
        ).pack(pady=(0, 25), padx=50)

        self.username_entry = ctk.CTkEntry(
            login_frame, placeholder_text="Username", width=280, height=45
        )
        self.username_entry.pack(pady=10, padx=50)

        self.password_entry = ctk.CTkEntry(
            login_frame,
            placeholder_text="Password",
            show="*",
            width=280,
            height=45,
        )
        self.password_entry.pack(pady=10, padx=50)

        # Bind ENTER key to auto-login
        self.password_entry.bind("<Return>", lambda event: self.handle_login())
        self.username_entry.bind("<Return>", lambda event: self.handle_login())

        login_btn = ctk.CTkButton(
            login_frame,
            text="Sign In",
            width=280,
            height=45,
            font=("Segoe UI", 13, "bold"),
            command=self.handle_login,
        )
        login_btn.pack(pady=(20, 10), padx=50)

        reg_btn = ctk.CTkButton(
            login_frame,
            text="Create New Account",
            fg_color="transparent",
            text_color=("gray10", "gray90"),
            hover_color="#333",
            width=280,
            height=40,
            command=self.show_register_frame,
        )
        reg_btn.pack(pady=(0, 35), padx=50)

    def show_register_frame(self):
        self.clear_container()

        reg_frame = ctk.CTkFrame(
            self.container,
            corner_radius=20,
            border_width=1,
            border_color="#333",
        )
        reg_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            reg_frame, text="👤 Register Account", font=("Segoe UI", 26, "bold")
        ).pack(pady=(30, 10), padx=50)

        self.reg_fullname = ctk.CTkEntry(
            reg_frame, placeholder_text="Full Name", width=280, height=42
        )
        self.reg_fullname.pack(pady=8, padx=50)

        self.reg_username = ctk.CTkEntry(
            reg_frame, placeholder_text="Username", width=280, height=42
        )
        self.reg_username.pack(pady=8, padx=50)

        self.reg_password = ctk.CTkEntry(
            reg_frame,
            placeholder_text="Password",
            show="*",
            width=280,
            height=42,
        )
        self.reg_password.pack(pady=8, padx=50)

        self.reg_role = ctk.CTkOptionMenu(
            reg_frame,
            values=["Cashier", "Manager", "Admin"],
            width=280,
            height=42,
        )
        self.reg_role.pack(pady=8, padx=50)

        save_btn = ctk.CTkButton(
            reg_frame,
            text="Register Now",
            width=280,
            height=45,
            font=("Segoe UI", 13, "bold"),
            command=self.handle_register,
        )
        save_btn.pack(pady=(20, 10), padx=50)

        back_btn = ctk.CTkButton(
            reg_frame,
            text="Back to Login",
            fg_color="transparent",
            text_color=("gray10", "gray90"),
            hover_color="#333",
            width=280,
            height=40,
            command=self.show_login_frame,
        )
        back_btn.pack(pady=(0, 30), padx=50)

    def handle_login(self):
        user = self.username_entry.get().strip()
        pw = self.password_entry.get().strip()
        if not user or not pw:
            messagebox.showerror(
                "Error", "Please fill in all fields!", parent=self
            )
            return
        result = self.auth.login(user, pw)
        if result:
            self.current_user = {
                "id": result[0],
                "username": result[1],
                "name": result[2],
                "role": result[3],
            }
            self.show_main_dashboard()
        else:
            messagebox.showerror(
                "Login Failed", "Invalid credentials!", parent=self
            )

    def handle_register(self):
        fname = self.reg_fullname.get().strip()
        uname = self.reg_username.get().strip()
        pw = self.reg_password.get().strip()
        role = self.reg_role.get()

        if not fname or not uname or not pw:
            messagebox.showerror(
                "Error", "All fields are required!", parent=self
            )
            return
        success, msg = self.auth.register_user(uname, pw, fname, role)
        if success:
            messagebox.showinfo("Success", msg, parent=self)
            self.show_login_frame()
        else:
            messagebox.showerror("Error", msg, parent=self)

    # ================= MAIN DASHBOARD =================
    def show_main_dashboard(self):
        self.clear_container()

        # Sidebar Navigation
        sidebar = ctk.CTkFrame(
            self.container, width=230, corner_radius=0, fg_color="#1e1e1e"
        )
        sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(
            sidebar, text="🛒 SmartShop", font=("Segoe UI", 22, "bold")
        ).pack(pady=(25, 5))
        ctk.CTkLabel(
            sidebar,
            text=f"Logged in: {self.current_user['name']}\n[{self.current_user['role']}]",
            text_color="gray",
            font=("Segoe UI", 11),
        ).pack(pady=(0, 25))

        btn_pos = ctk.CTkButton(
            sidebar,
            text="💳 Billing / POS",
            anchor="w",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.load_pos_view,
        )
        btn_pos.pack(fill="x", padx=15, pady=6)

        btn_products = ctk.CTkButton(
            sidebar,
            text="📦 Products",
            anchor="w",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.load_products_view,
        )
        btn_products.pack(fill="x", padx=15, pady=6)

        btn_categories = ctk.CTkButton(
            sidebar,
            text="📁 Categories",
            anchor="w",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.load_categories_view,
        )
        btn_categories.pack(fill="x", padx=15, pady=6)

        btn_reports = ctk.CTkButton(
            sidebar,
            text="📊 Sales Reports",
            anchor="w",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.load_reports_view,
        )
        btn_reports.pack(fill="x", padx=15, pady=6)

        logout_btn = ctk.CTkButton(
            sidebar,
            text="🚪 Logout",
            fg_color="#D32F2F",
            hover_color="#9A0007",
            anchor="w",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.show_login_frame,
        )
        logout_btn.pack(side="bottom", fill="x", padx=15, pady=25)

        self.content_frame = ctk.CTkFrame(
            self.container, fg_color="transparent"
        )
        self.content_frame.pack(
            side="right", fill="both", expand=True, padx=20, pady=20
        )

        self.load_pos_view()

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    # ================= VIEW 1: POS SYSTEM =================
    def load_pos_view(self):
        self.clear_content()
        self.cart = []

        # Left Panel: Products Selection
        left_panel = ctk.CTkFrame(self.content_frame, corner_radius=15)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))

        search_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        search_frame.pack(fill="x", padx=15, pady=15)

        self.pos_search = ctk.CTkEntry(
            search_frame,
            placeholder_text="🔍 Search product name or barcode...",
            height=40,
        )
        self.pos_search.pack(fill="x", expand=True)
        self.pos_search.bind("<KeyRelease>", lambda e: self.update_pos_products())

        table_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        table_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        cols = ("ID", "Barcode", "Name", "Price", "Stock")
        self.pos_tree = ttk.Treeview(
            table_frame, columns=cols, show="headings"
        )

        self.pos_tree.heading("ID", text="ID")
        self.pos_tree.column("ID", width=50, anchor="center")
        self.pos_tree.heading("Barcode", text="Barcode")
        self.pos_tree.column("Barcode", width=100, anchor="center")
        self.pos_tree.heading("Name", text="Product Name")
        self.pos_tree.column("Name", width=250)
        self.pos_tree.heading("Price", text="Price (LKR)")
        self.pos_tree.column("Price", width=100, anchor="e")
        self.pos_tree.heading("Stock", text="Stock")
        self.pos_tree.column("Stock", width=80, anchor="center")

        self.pos_tree.pack(fill="both", expand=True)
        self.pos_tree.bind("<Double-1>", lambda e: self.add_to_cart())

        add_btn = ctk.CTkButton(
            left_panel,
            text="➕ Add Selected Item to Cart",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.add_to_cart,
        )
        add_btn.pack(fill="x", padx=15, pady=(0, 15))

        # Right Panel: Cart & Billing
        right_panel = ctk.CTkFrame(
            self.content_frame, width=420, corner_radius=15
        )
        right_panel.pack(side="right", fill="both", padx=(10, 0))

        ctk.CTkLabel(
            right_panel,
            text="🛒 Current Order Cart",
            font=("Segoe UI", 18, "bold"),
        ).pack(pady=15)

        cart_cols = ("Name", "Qty", "Price", "Total")
        self.cart_tree = ttk.Treeview(
            right_panel, columns=cart_cols, show="headings"
        )
        self.cart_tree.heading("Name", text="Item")
        self.cart_tree.column("Name", width=140)
        self.cart_tree.heading("Qty", text="Qty")
        self.cart_tree.column("Qty", width=50, anchor="center")
        self.cart_tree.heading("Price", text="Price")
        self.cart_tree.column("Price", width=80, anchor="e")
        self.cart_tree.heading("Total", text="Subtotal")
        self.cart_tree.column("Total", width=90, anchor="e")

        self.cart_tree.pack(fill="both", expand=True, padx=15, pady=10)

        # ============================================================
        # FEATURE 2: REMOVE ITEMS FROM CART - BUTTON START
        # ============================================================

        # Create a red button that allows the user to remove
        # selected products from the shopping cart.
        # When clicked, it calls the remove_from_cart function.
        remove_btn = ctk.CTkButton(
            right_panel,
            text="🗑 Remove Selected Items from Cart",
            fg_color="#D32F2F",
            hover_color="#9A0007",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.remove_from_cart,
        )

        # Display the remove button underneath the cart table.
        remove_btn.pack(fill="x", padx=15, pady=5)

        # ============================================================
        # FEATURE 2: REMOVE ITEMS FROM CART - BUTTON END
        # ============================================================

        self.total_label = ctk.CTkLabel(
            right_panel,
            text="Total: LKR 0.00",
            font=("Segoe UI", 22, "bold"),
            text_color="#2ECC71",
        )
        self.total_label.pack(pady=10)

        checkout_btn = ctk.CTkButton(
            right_panel,
            text="💳 Checkout & Generate Receipt Image",
            fg_color="#27AE60",
            hover_color="#1E8449",
            height=50,
            font=("Segoe UI", 13, "bold"),
            command=self.process_checkout,
        )
        checkout_btn.pack(fill="x", padx=15, pady=15)

        self.update_pos_products()

    def update_pos_products(self):
        query = self.pos_search.get().strip()
        for row in self.pos_tree.get_children():
            self.pos_tree.delete(row)

        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            if query:
                cursor.execute(
                    "SELECT id, barcode, name, price, stock FROM products WHERE name LIKE ? OR barcode LIKE ?",
                    (f"%{query}%", f"%{query}%"),
                )
            else:
                cursor.execute(
                    "SELECT id, barcode, name, price, stock FROM products"
                )

            for row in cursor.fetchall():
                formatted_row = (
                    row[0],
                    row[1],
                    row[2],
                    f"{float(row[3]):.2f}",
                    row[4],
                )
                self.pos_tree.insert("", "end", values=formatted_row)


    # FEATURE 1: SELECT PRODUCT QUANTITY - START
   
    def add_to_cart(self):

        # Get the selected product from the product table.
        selected = self.pos_tree.selection()

        # Stop the function if no product is selected.
        if not selected:
            return

        # Retrieve the selected product's information.
        item = self.pos_tree.item(selected[0])["values"]

        # Convert the product information into the correct data types.
        p_id = int(item[0])
        name = str(item[2])
        price = float(item[3])
        stock = int(item[4])

        # Check whether the selected product is already in the cart.
        existing_item = None

        for cart_item in self.cart:
            if cart_item["id"] == p_id:
                existing_item = cart_item
                break

        # Set the available quantity to the product's current stock.
        available = stock

        # Subtract the quantity already in the cart from available stock.
        # This prevents the user from adding more than the store has.
        if existing_item is not None:
            available -= existing_item["qty"]

        # Display a warning if there is no remaining stock to add.
        if available <= 0:
            messagebox.showwarning(
                "Stock Limit",
                "No more stock available!",
                parent=self
            )
            return

        # Create a popup window asking the user to enter a quantity.
        # Display the selected product name and available quantity.
        dialog = ctk.CTkInputDialog(
            title="Select Product Quantity",
            text=f"Product: {name}\n"
                 f"Available quantity: {available}\n\n"
                 "Enter quantity:"
        )

        # Retrieve the quantity entered by the user.
        quantity_input = dialog.get_input()

        # Stop the function if the user clicks Cancel or closes the popup.
        if quantity_input is None:
            return

        # Convert the entered quantity into an integer.
        # Display a warning if the user enters letters, decimals,
        # or leaves the input field empty.
        try:
            quantity = int(quantity_input)
        except ValueError:
            messagebox.showwarning(
                "Invalid Quantity",
                "Please enter a whole number!",
                parent=self
            )
            return

        # Check that the entered quantity is greater than zero
        # and does not exceed the available stock.
        if quantity <= 0 or quantity > available:
            messagebox.showwarning(
                "Invalid Quantity",
                f"Enter a quantity between 1 and {available}.",
                parent=self
            )
            return

        # If the product is already in the cart, increase its quantity
        # and recalculate its subtotal.
        if existing_item is not None:
            existing_item["qty"] += quantity
            existing_item["subtotal"] = (
                existing_item["qty"] * existing_item["price"]
            )

        # If the product is not already in the cart,
        # add it as a new item using the selected quantity.
        else:
            self.cart.append(
                {
                    "id": p_id,
                    "name": name,
                    "qty": quantity,
                    "price": price,
                    "subtotal": price * quantity,
                }
            )

        # Refresh the cart table to display the updated quantity,
        # product subtotal, and total amount of the entire cart.
        self.refresh_cart_view()


    # FEATURE 1: SELECT PRODUCT QUANTITY - END


    # FEATURE 2: REMOVE ITEMS FROM CART - FUNCTION START

    def remove_from_cart(self):

        # Get the selected items from the shopping cart table.
        selected = self.cart_tree.selection()

        # Display a warning if the user has not selected any items.
        if not selected:
            messagebox.showwarning(
                "No Item Selected",
                "Please select an item from the cart to remove.",
                parent=self
            )
            return

        # Get the position of each selected item in the cart.
        # The cart table and the cart list are in the same order.
        selected_indexes = []

        for item in selected:
            index = self.cart_tree.index(item)
            selected_indexes.append(index)

        # Sort the selected positions from highest to lowest.
        # Removing items backwards prevents the positions of
        # other selected items from changing during removal.
        selected_indexes.sort(reverse=True)

        # Remove each selected item from the shopping cart list.
        # This removes the entire quantity of the selected product.
        for index in selected_indexes:
            self.cart.pop(index)

        # Refresh the cart table and recalculate the total price.
        self.refresh_cart_view()

    # FEATURE 2: REMOVE ITEMS FROM CART - FUNCTION END

    def refresh_cart_view(self):
        for row in self.cart_tree.get_children():
            self.cart_tree.delete(row)
        total = 0.0
        for item in self.cart:
            self.cart_tree.insert(
                "",
                "end",
                values=(
                    item["name"],
                    item["qty"],
                    f"{item['price']:.2f}",
                    f"{item['subtotal']:.2f}",
                ),
            )
            total += float(item["subtotal"])
        self.total_label.configure(text=f"Total: LKR {total:.2f}")

    # ================= RECEIPT GENERATOR =================
    def generate_receipt_image(self, sale_id, total_amount, date_time):
        os.makedirs("receipts", exist_ok=True)
        filename = f"receipts/receipt_{sale_id}.png"

        # Image settings
        img_w, img_h = 400, 220 + (len(self.cart) * 30) + 120
        image = Image.new("RGB", (img_w, img_h), color="white")
        draw = ImageDraw.Draw(image)

        # Header
        draw.text(
            (110, 20), "SMARTSHOP POS", fill="black", font_size=22
        )
        draw.text(
            (100, 50),
            "No. 123, Main Street, Colombo",
            fill="gray",
            font_size=12,
        )
        draw.text(
            (10, 80), f"Receipt ID: #{sale_id}", fill="black", font_size=12
        )
        draw.text((10, 100), f"Date: {date_time}", fill="black", font_size=12)
        draw.text(
            (10, 120),
            f"Cashier: {self.current_user['name']}",
            fill="black",
            font_size=12,
        )

        draw.line([(10, 145), (390, 145)], fill="black", width=1)

        # Cart Items
        y = 155
        draw.text((10, y), "Item", fill="black", font_size=12)
        draw.text((200, y), "Qty x Price", fill="black", font_size=12)
        draw.text((310, y), "Subtotal", fill="black", font_size=12)
        y += 25

        for item in self.cart:
            name_str = (
                item["name"][:18] + ".."
                if len(item["name"]) > 18
                else item["name"]
            )
            draw.text((10, y), name_str, fill="black", font_size=12)
            draw.text(
                (200, y),
                f"{item['qty']} x {item['price']:.2f}",
                fill="black",
                font_size=12,
            )
            draw.text(
                (310, y), f"LKR {item['subtotal']:.2f}", fill="black", font_size=12
            )
            y += 25

        draw.line([(10, y), (390, y)], fill="black", width=1)
        y += 15

        draw.text(
            (10, y),
            f"TOTAL AMOUNT: LKR {total_amount:.2f}",
            fill="black",
            font_size=16,
        )
        y += 40
        draw.text(
            (110, y),
            "Thank you for shopping with us!",
            fill="gray",
            font_size=12,
        )

        image.save(filename)
        return filename

    def process_checkout(self):
        if not self.cart:
            messagebox.showwarning(
                "Empty Cart", "Please add items to cart first!"
            )
            return

        total_amount = sum(float(item["subtotal"]) for item in self.cart)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO sales (total_amount, date_time, cashier) VALUES (?, ?, ?)",
                (total_amount, now, self.current_user["name"]),
            )
            sale_id = cursor.lastrowid

            for item in self.cart:
                cursor.execute(
                    "INSERT INTO sale_items (sale_id, product_id, quantity, subtotal) VALUES (?, ?, ?, ?)",
                    (sale_id, item["id"], item["qty"], item["subtotal"]),
                )
                cursor.execute(
                    "UPDATE products SET stock = stock - ? WHERE id = ?",
                    (item["qty"], item["id"]),
                )
            conn.commit()

        # Generate Receipt Image File
        receipt_file = self.generate_receipt_image(
            sale_id, total_amount, now
        )

        messagebox.showinfo(
            "Success",
            f"Bill Processed Successfully!\n\nTotal: LKR {total_amount:.2f}\nReceipt Saved to: {receipt_file}",
        )
        self.cart = []
        self.refresh_cart_view()
        self.update_pos_products()

    # ================= VIEW 2: PRODUCTS =================
    def load_products_view(self):
        self.clear_content()

        ctk.CTkLabel(
            self.content_frame,
            text="📦 Product Management",
            font=("Segoe UI", 20, "bold"),
        ).pack(anchor="w", pady=10)

        form_frame = ctk.CTkFrame(self.content_frame, corner_radius=15)
        form_frame.pack(fill="x", pady=10)

        self.p_barcode = ctk.CTkEntry(
            form_frame, placeholder_text="Barcode", width=150, height=38
        )
        self.p_barcode.grid(row=0, column=0, padx=10, pady=15)

        self.p_name = ctk.CTkEntry(
            form_frame, placeholder_text="Product Name", width=220, height=38
        )
        self.p_name.grid(row=0, column=1, padx=10, pady=15)

        self.p_price = ctk.CTkEntry(
            form_frame, placeholder_text="Price (LKR)", width=120, height=38
        )
        self.p_price.grid(row=0, column=2, padx=10, pady=15)

        self.p_stock = ctk.CTkEntry(
            form_frame, placeholder_text="Stock Qty", width=120, height=38
        )
        self.p_stock.grid(row=0, column=3, padx=10, pady=15)

        save_p_btn = ctk.CTkButton(
            form_frame,
            text="➕ Add Product",
            height=38,
            font=("Segoe UI", 12, "bold"),
            command=self.save_product,
        )
        save_p_btn.grid(row=0, column=4, padx=10, pady=15)

        cols = ("ID", "Barcode", "Name", "Price", "Stock")
        self.prod_tree = ttk.Treeview(
            self.content_frame, columns=cols, show="headings"
        )
        for col in cols:
            self.prod_tree.heading(col, text=col)
        self.prod_tree.pack(fill="both", expand=True, pady=10)

        # ============================================================
        # FEATURE 3: EDIT EXISTING PRODUCTS - BUTTON START
        # ============================================================

        # Create a button that allows the user to edit
        # a selected product from the product table.
        # When clicked, it calls the edit_product function.
        edit_btn = ctk.CTkButton(
            self.content_frame,
            text="✏ Edit Selected Product",
            height=42,
            font=("Segoe UI", 12, "bold"),
            command=self.edit_product,
        )

        # Display the edit button underneath the product table.
        edit_btn.pack(fill="x", pady=10)

        # ============================================================
        # FEATURE 3: EDIT EXISTING PRODUCTS - BUTTON END
        # ============================================================

        self.refresh_products_list()

    def save_product(self):
        code = self.p_barcode.get().strip()
        name = self.p_name.get().strip()
        price = self.p_price.get().strip()
        stock = self.p_stock.get().strip()

        if not code or not name or not price or not stock:
            messagebox.showerror(
                "Error", "Please fill all fields!", parent=self
            )
            return

        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO products (barcode, name, price, stock) VALUES (?, ?, ?, ?)",
                    (code, name, float(price), int(stock)),
                )
                conn.commit()
            messagebox.showinfo("Success", "Product added successfully!")
            self.refresh_products_list()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Barcode already exists!")

    
    # FEATURE 3: EDIT EXISTING PRODUCTS 
   
    def edit_product(self):

        # Get the selected product from the product table.
        selected = self.prod_tree.selection()

        # Display a warning if the user has not selected
        # exactly one product to edit.
        if len(selected) != 1:
            messagebox.showwarning(
                "Select Product",
                "Please select one product to edit.",
                parent=self
            )
            return

        # Get the selected product's unique ID.
        # The ID identifies which product will be updated.
        item = self.prod_tree.item(selected[0])["values"]
        product_id = int(item[0])

        # Retrieve the product's current information from the database.
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT barcode, name, price, stock FROM products WHERE id = ?",
                (product_id,)
            )
            product = cursor.fetchone()

        # Stop the function if the product no longer exists.
        if product is None:
            messagebox.showerror(
                "Error",
                "Product not found!",
                parent=self
            )
            self.refresh_products_list()
            return

        # Create a popup window for editing the selected product.
        edit_window = ctk.CTkToplevel(self)
        edit_window.title("Edit Product")
        edit_window.geometry("400x470")
        edit_window.resizable(False, False)

        # Keep the popup associated with the main application.
        edit_window.transient(self)

        # Display the title at the top of the popup.
        ctk.CTkLabel(
            edit_window,
            text="Edit Product Information",
            font=("Segoe UI", 20, "bold")
        ).pack(pady=15)

        # Display the product ID.
        # The ID is not editable because it identifies the product.
        ctk.CTkLabel(
            edit_window,
            text=f"Product ID: {product_id}",
            text_color="gray"
        ).pack(pady=(0, 10))

        # Create the barcode input field.
        ctk.CTkLabel(
            edit_window,
            text="Barcode"
        ).pack()

        barcode_entry = ctk.CTkEntry(
            edit_window,
            width=320,
            height=38
        )
        barcode_entry.pack(pady=(0, 10))

        # Fill the barcode field with the existing barcode.
        barcode_entry.insert(0, str(product[0]))

        # Create the product name input field.
        ctk.CTkLabel(
            edit_window,
            text="Product Name"
        ).pack()

        name_entry = ctk.CTkEntry(
            edit_window,
            width=320,
            height=38
        )
        name_entry.pack(pady=(0, 10))

        # Fill the name field with the existing product name.
        name_entry.insert(0, str(product[1]))

        # Create the price input field.
        ctk.CTkLabel(
            edit_window,
            text="Price (LKR)"
        ).pack()

        price_entry = ctk.CTkEntry(
            edit_window,
            width=320,
            height=38
        )
        price_entry.pack(pady=(0, 10))

        # Fill the price field with the existing product price.
        price_entry.insert(0, str(product[2]))

        # Create the stock quantity input field.
        ctk.CTkLabel(
            edit_window,
            text="Stock Quantity"
        ).pack()

        stock_entry = ctk.CTkEntry(
            edit_window,
            width=320,
            height=38
        )
        stock_entry.pack(pady=(0, 10))

        # Fill the stock field with the existing stock quantity.
        stock_entry.insert(0, str(product[3]))

        # --------------------------------------------------------
        # SAVE PRODUCT CHANGES
        # --------------------------------------------------------

        # This function runs when the user clicks Save Changes.
        def save_changes():

            # Get the updated information from the input fields.
            new_barcode = barcode_entry.get().strip()
            new_name = name_entry.get().strip()
            new_price = price_entry.get().strip()
            new_stock = stock_entry.get().strip()

            # Check that none of the input fields are empty.
            if not new_barcode or not new_name or not new_price or not new_stock:
                messagebox.showwarning(
                    "Missing Information",
                    "Please fill in all fields.",
                    parent=edit_window
                )
                return

            # Convert the price into a decimal number
            # and the stock quantity into a whole number.
            try:
                new_price = float(new_price)
                new_stock = int(new_stock)

            # Display a warning if the user enters invalid numbers.
            except ValueError:
                messagebox.showwarning(
                    "Invalid Information",
                    "Price must be a number and stock must be a whole number.",
                    parent=edit_window
                )
                return

            # Make sure the price is a valid, non-negative number.
            # Make sure stock is not negative or too large for SQLite.
            if not (0 <= new_price < float("inf")) or not (0 <= new_stock <= 9223372036854775807):
                messagebox.showwarning(
                    "Invalid Information",
                    "Enter a valid non-negative price and stock quantity.",
                    parent=edit_window
                )
                return

            # Update the selected product in the database.
            try:
                with self.db.get_connection() as conn:
                    cursor = conn.cursor()

                    # Use UPDATE instead of INSERT because the product
                    # already exists in the database.
                    # The WHERE clause ensures that only the selected
                    # product is updated using its unique ID.
                    cursor.execute(
                        """
                        UPDATE products
                        SET barcode = ?, name = ?, price = ?, stock = ?
                        WHERE id = ?
                        """,
                        (
                            new_barcode,
                            new_name,
                            new_price,
                            new_stock,
                            product_id
                        )
                    )

                    # Save the changes to the database.
                    conn.commit()

            # Display an error if the new barcode is already
            # being used by another product.
            except sqlite3.IntegrityError:
                messagebox.showerror(
                    "Duplicate Barcode",
                    "This barcode already exists!",
                    parent=edit_window
                )
                return

            # Display an error if the database update fails.
            except sqlite3.Error as error:
                messagebox.showerror(
                    "Database Error",
                    str(error),
                    parent=edit_window
                )
                return

            # Close the editing popup after saving the changes.
            edit_window.destroy()

            # Refresh the product table with the updated information.
            self.refresh_products_list()

            # Display a message confirming the successful update.
            messagebox.showinfo(
                "Success",
                "Product updated successfully!",
                parent=self
            )

        # --------------------------------------------------------
        # POPUP BUTTONS
        # --------------------------------------------------------

        # Create a frame to hold the Save and Cancel buttons.
        button_frame = ctk.CTkFrame(
            edit_window,
            fg_color="transparent"
        )
        button_frame.pack(pady=15)

        # Create a green Save Changes button.
        # Clicking this button runs the save_changes function.
        save_btn = ctk.CTkButton(
            button_frame,
            text="Save Changes",
            fg_color="#27AE60",
            hover_color="#1E8449",
            width=150,
            height=40,
            command=save_changes
        )
        save_btn.pack(side="left", padx=5)

        # Create a red Cancel button.
        # Clicking Cancel closes the popup without saving changes.
        cancel_btn = ctk.CTkButton(
            button_frame,
            text="Cancel",
            fg_color="#D32F2F",
            hover_color="#9A0007",
            width=150,
            height=40,
            command=edit_window.destroy
        )
        cancel_btn.pack(side="left", padx=5)

        # Wait until the popup is visible before making it active.
        edit_window.wait_visibility()

        # Prevent interaction with the main window
        # until the editing popup is closed.
        edit_window.grab_set()

        # Place the cursor in the barcode input field.
        barcode_entry.focus_set()


    # FEATURE 3: EDIT EXISTING PRODUCTS 
    

    def refresh_products_list(self):
        for row in self.prod_tree.get_children():
            self.prod_tree.delete(row)
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, barcode, name, price, stock FROM products"
            )
            for row in cursor.fetchall():
                self.prod_tree.insert(
                    "",
                    "end",
                    values=(
                        row[0],
                        row[1],
                        row[2],
                        f"{float(row[3]):.2f}",
                        row[4],
                    ),
                )

    # ================= VIEW 3: CATEGORIES =================
    def load_categories_view(self):
        self.clear_content()

        ctk.CTkLabel(
            self.content_frame,
            text="📁 Category Management",
            font=("Segoe UI", 20, "bold"),
        ).pack(anchor="w", pady=10)

        form_frame = ctk.CTkFrame(self.content_frame, corner_radius=15)
        form_frame.pack(fill="x", pady=10)

        self.cat_name = ctk.CTkEntry(
            form_frame, placeholder_text="Category Name", width=250, height=38
        )
        self.cat_name.pack(side="left", padx=15, pady=15)

        add_cat_btn = ctk.CTkButton(
            form_frame,
            text="➕ Add Category",
            height=38,
            font=("Segoe UI", 12, "bold"),
            command=self.add_category,
        )
        add_cat_btn.pack(side="left", padx=10, pady=15)

        self.cat_listbox = ctk.CTkTextbox(
            self.content_frame, height=300, corner_radius=15
        )
        self.cat_listbox.pack(fill="both", expand=True, pady=10)

        self.refresh_categories()

    def add_category(self):
        name = self.cat_name.get().strip()
        if not name:
            return
        try:
            with self.db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO categories (name) VALUES (?)", (name,)
                )
                conn.commit()
            self.cat_name.delete(0, "end")
            self.refresh_categories()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Category already exists!")

    def refresh_categories(self):
        self.cat_listbox.delete("1.0", "end")
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name FROM categories")
            for row in cursor.fetchall():
                self.cat_listbox.insert("end", f"• ID: {row[0]} | Name: {row[1]}\n")

    # ================= VIEW 4: REPORTS =================
    def load_reports_view(self):
        self.clear_content()

        ctk.CTkLabel(
            self.content_frame,
            text="📊 Sales Reports & Analytics",
            font=("Segoe UI", 20, "bold"),
        ).pack(anchor="w", pady=10)

        cols = ("Sale ID", "Total Amount (LKR)", "Date & Time", "Cashier")
        report_tree = ttk.Treeview(
            self.content_frame, columns=cols, show="headings"
        )
        for col in cols:
            report_tree.heading(col, text=col)
        report_tree.pack(fill="both", expand=True, pady=10)

        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, total_amount, date_time, cashier FROM sales ORDER BY id DESC"
            )
            for row in cursor.fetchall():
                report_tree.insert(
                    "",
                    "end",
                    values=(
                        row[0],
                        f"{float(row[1]):.2f}",
                        row[2],
                        row[3],
                    ),
                )


if __name__ == "__main__":
    app = ModernShopApp()
    app.mainloop()