# 🛒 SmartShop POS & Inventory Management System

> **A modern, sleek, and high-performance Desktop Point of Sale (POS) application built with Python, CustomTkinter, and SQLite.**

---

## 📸 System Previews

### 🖥️ Main Dashboard & Billing Interface
![SmartShop System Interface](image.png)

### 🧾 Auto-Generated PNG Bill Receipt
![Sample Receipt Preview](receipts/receipt_1.png)

---

## ✨ Key Features

* 💳 **Interactive POS Billing Engine:** Fast product search, real-time cart subtotal calculation, and instant stock checking.
* 🧾 **Automated Receipt Generation:** Automatically exports pixel-perfect, custom PNG bill receipts directly into the `receipts/` directory using Pillow (PIL).
* 🔒 **Role-Based Authentication:** Secure Login and Registration system with SHA-256 password hashing (Admin, Manager, and Cashier roles).
* ⚡ **Convenient Auto-Login:** Instant login functionality triggered by pressing the `Enter` key on password entry.
* 📦 **Product & Inventory Management:** Add, track, and update product stocks, barcodes, and pricing in real time.
* 📁 **Category & Sales Analytics:** Organize products into categories and view full sales transaction history reports.
* 🎨 **Modern Dark Glassmorphic UI:** Built using `CustomTkinter` and custom `Treeview` styling for a premium desktop UI experience.

---

## 🛠️ Tech Stack

| Component | Technology / Library |
| :--- | :--- |
| **Language** | Python 3.x |
| **GUI Framework** | `CustomTkinter`, `tkinter.ttk` |
| **Database** | SQLite3 (`shop_system.db`) |
| **Image Processing** | Pillow (`PIL`) |
| **Security** | `hashlib` (SHA-256 Hashing) |

---

## 📂 Project Structure

```text
smartshop-pos-management-system/
├── app.py              # Main Application Code (GUI & Logic)
├── product.py          # Script for seeding database with products
├── shop_system.db      # SQLite Database File
├── requirements.txt    # Required Python Packages
├── image.png           # POS Interface Screenshot Preview
├── receipts/           # Auto-generated Receipt Images Output
└── README.md           # Project Documentation
