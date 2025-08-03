# Fruit Shopping Cart System

This project implements a simple fruit shopping cart system using Python. It consists of two main files: `backend.py` and `frontend.py`.

## Files Overview

### 1. `backend.py`
This file contains the backend logic for managing the inventory and shopping cart. It includes the following functionalities:

- **Inventory Management**: 
  - An `inventory` dictionary stores the available items and their prices.
  - A `buy_cart` dictionary keeps track of items added to the cart.

- **Functions**:
  - `add_to_cart(item, quantity)`: Adds a specified quantity of an item to the cart. If the item is already in the cart, it updates the quantity.
  - `remove_from_cart(item, quantity)`: Removes a specified quantity of an item from the cart. If the quantity becomes zero, the item is removed from the cart.
  - `view_cart(buy_cart)`: Displays the current items in the cart, their quantities, and the total cost.
  - `checkout()`: Calculates the total cost of items in the cart, displays a thank-you message, and clears the cart.

### 2. `frontend.py`
This file provides a user interface for interacting with the shopping cart system using the Gradio library. It includes:

- **Global Variables**:
  - `cart`: A global variable to store the current cart state.

- **Functions**:
  - `total_cost(cart_items)`: Calculates the total cost of items in the cart.
  - `gradio_interface(item_id, item_quantity_input, item_id_remove, item_quantity_remove)`: Handles adding/removing items, displaying the cart, and calculating the total cost.
  - `launch_gradio()`: Creates and launches a Gradio interface for the shopping cart system.

- **Gradio Interface**:
  - Allows users to:
    - Add items to the cart by selecting from a dropdown and specifying the quantity.
    - Remove items from the cart by selecting from a dropdown and specifying the quantity.
    - View the current cart and total cost.
    - Checkout and clear the cart.

## How to Run

1. Install the required dependencies:
   ```
   pip install gradio pandas
   ```

2. Run the `frontend.py` file to launch the Gradio interface:
   ```
   python frontend.py
   ```

3. Use the interface to interact with the shopping cart system.

## Example Usage

- Add items to the cart (e.g., 2 Apples, 3 Bananas).
- View the cart to see the items and their total cost.
- Remove items from the cart or proceed to checkout.

## Project Structure

```
.
├── backend.py   # Backend logic for inventory and cart management
├── frontend.py  # Gradio-based user interface for the shopping cart system
└── __pycache__/ # Compiled Python files (auto-generated)
```

Enjoy shopping with the Fruit Shopping Cart System!