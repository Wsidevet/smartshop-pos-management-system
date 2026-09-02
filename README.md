<div align="center">

# 🛒 SmartShop — POS & Inventory Management System

**A modern, sleek, and high-performance Desktop Point of Sale (POS) application**
built with **Python**, **CustomTkinter**, and **SQLite**.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-2CC985?style=for-the-badge)
![SQLite](https://img.shields.io/badge/Database-SQLite3-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

</div>

---

## 📖 Table of Contents

- [System Previews](#-system-previews)
- [Key Features](#-key-features)
- [Tech Stack](#️-tech-stack)
- [Project Structure](#-project-structure)
- [Quick Start Guide](#-quick-start-guide)
- [Default Credentials](#-default-credentials)
- [License](#-license)

---

## 📸 System Previews

### 🖥️ Main Dashboard & Billing Interface
![SmartShop System Interface](image.png)

### 🧾 Auto-Generated PNG Bill Receipt
![Sample Receipt Preview](receipts/receipt_1.png)

---

## ✨ Key Features

| | Feature | Description |
|---|---|---|
| 💳 | **Interactive POS Billing Engine** | Fast product search, real-time cart subtotal calculation, and instant stock checking. |
| 🧾 | **Automated Receipt Generation** | Automatically exports pixel-perfect, custom PNG bill receipts directly into the `receipts/` directory using Pillow (PIL). |
| 🔒 | **Role-Based Authentication** | Secure login and registration system with SHA-256 password hashing (Admin, Manager, and Cashier roles). |
| ⚡ | **Convenient Auto-Login** | Instant login triggered by pressing `Enter` on the password field. |
| 📦 | **Product & Inventory Management** | Add, track, and update product stocks, barcodes, and pricing in real time. |
| 📁 | **Category & Sales Analytics** | Organize products into categories and view full sales transaction history reports. |
| 🎨 | **Modern Dark Glassmorphic UI** | Built using `CustomTkinter` and custom `Treeview` styling for a premium desktop experience. |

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
├── image.png            # POS Interface Screenshot Preview
├── receipts/            # Auto-generated Receipt Images Output
└── README.md            # Project Documentation
```

---

## 🚀 Quick Start Guide

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/diloshan-dev/smartshop-pos-management-system.git
cd smartshop-pos-management-system
```

### 2️⃣ Install Required Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Application
```bash
python app.py
```

---

## 🔑 Default Credentials

First-time login credentials for testing:

| Field | Value |
| :--- | :--- |
| **Username** | `admin` |
| **Password** | `admin123` |

> ⚠️ Change these credentials immediately after first login in a production environment.

---

## 📜 License

This project is open-source and available under the **MIT License**.

---

<div align="center">

Made with ❤️ using Python & CustomTkinter

</div>
