# SmartShop – POS & Inventory Management System

## Original Project

This project is an improved version of the original SmartShop POS and Inventory Management System.

Original Repository:
https://github.com/diloshan-dev/smartshop-pos-management-system

## Original Functionality

SmartShop is a desktop Point of Sale (POS) and inventory management application built using Python, CustomTkinter, and SQLite.

The original application allows users to:

- Add and manage products.
- Search for products by name or barcode.
- Add products to a shopping cart.
- Process sales and generate receipts.
- Track inventory.
- View sales reports.
- Register and log in to user accounts.

## Improvements Implemented

### 1. Select Product Quantity

The original application only allowed users to add one product at a time.

A popup window was added that allows users to enter the desired quantity when adding a product to the cart. The program also checks that the quantity is valid and does not exceed the available stock.

### 2. Remove Items from Cart

The original application did not allow users to remove products from the shopping cart.

A Remove Selected Items button was added that allows users to remove one or multiple selected products from the cart. The total price is automatically updated after removing items.

### 3. Edit Existing Products

The original application did not provide an option to edit existing product information.

An Edit Selected Product button was added to the Product Management page. A popup window allows users to update the following information:

- Product name
- Barcode
- Price
- Stock quantity

The changes are saved to the SQLite database, and the product table is automatically refreshed.

## Technologies Used

- Python
- CustomTkinter
- Tkinter
- SQLite
- Pillow

## Installation and Run Instructions

### 1. Requirements

Make sure Python 3 is installed on your computer.

### 2. Install Dependencies

Open a terminal inside the project folder and run:

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python app.py
```

### Default Login Credentials

- Username: admin
- Password: admin123

## Testing

The following test cases are used to verify the improvements:

### Feature 1: Select Product Quantity

- Adding multiple quantities of a product.
- Adding a product that is already in the cart.
- Entering invalid or negative quantities.
- Entering a quantity greater than the available stock.
- Cancelling the quantity popup.

### Feature 2: Remove Items from Cart

- Removing a single product.
- Removing multiple products.
- Removing all products from the cart.
- Clicking remove without selecting a product.
- Checking that the total price updates correctly.

### Feature 3: Edit Existing Products

- Editing product names, barcodes, prices, and stock quantities.
- Entering invalid prices or stock quantities.
- Entering duplicate barcodes.
- Cancelling changes without saving.
- Checking that changes remain saved after restarting the application.

## Known Limitations

- Removing a product removes its entire quantity from the cart.
- Only one existing product can be edited at a time.
- The application uses a local SQLite database.
- The application has not been designed for multiple locations or simultaneous users.

## Generative AI Usage

Generative AI was used to assist me in areas where I got stuck, help create the user interface for the new features, and provide code suggestions. I focused on developing and understanding the logic behind each improvement and how the features work within the existing application.

AI was also used to assist with troubleshooting, input validation, and code comments.

## License

This project retains the MIT License from the original repository.

Credit goes to the original developer for creating the SmartShop POS and Inventory Management System.
