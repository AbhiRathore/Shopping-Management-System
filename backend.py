## create item inventory

inventory = ({"Apple": 1.00, "Banana": 0.50, "Orange": 0.75, "Grapes": 2.00}) ## the inventory dictionary
buy_cart = {} ## the cart dictionary


print(f"{'Item':<10} {'Price':<10} {'Quantity':<10}")
for item, price in inventory.items():
    print(f"{item:<10} ${price:<10.2f} {0:<10}")  # Quantity is initialized to 0


def add_to_cart(item, quantity):
    print(f"Adding to cart...':{quantity}")
    rm = ""

    if item in inventory:
        if item in buy_cart:
            buy_cart[item] += quantity
        else:
            buy_cart[item] = quantity
        print(f"Added {quantity} {item}(s) to your cart.")
        rm = f"Added {quantity} {item}(s) to your cart."
    else:
        print(f"{item} is not available in the inventory.")
        rm = f"{item} is not available in the inventory."

    return buy_cart,rm # Return the updated cart

def remove_from_cart(item, quantity):
    rm = ""
    if item in buy_cart:
        if buy_cart[item] >= quantity:
            buy_cart[item] -= quantity
            if buy_cart[item] == 0:
                del buy_cart[item]
            print(f"Removed {quantity} {item}(s) from your cart.")
            rm = f"Removed {quantity} {item}(s) from your cart."
        else:
            print(f"Cannot remove {quantity} {item}(s) as you only have {buy_cart[item]} in your cart.")
            rm = f"Cannot remove {quantity} {item}(s) as you only have {buy_cart[item]} in your cart."
    else:
        print(f"{item} is not in your cart.")
        rm = f"{item} is not in your cart."

    return buy_cart,rm  # Return the updated cart


def view_cart(buy_cart):
    if not buy_cart:
        print("Your cart is empty.")
    else:
        cart_str = ""
        cart_str += "+" * 50 + "\n"
        cart_str += f"{'Your Cart'.center(40)}" + "\n"
        cart_str += "+" * 50 + "\n"
        cart_str += f"{'Item':<10} {'Quantity':<10} {'Price per kg':<10}" + "\n"
        cart_str += "-" * 50 + "\n"
        for item, quantity in buy_cart.items():
            price = inventory[item] * quantity
            cart_str += f"{item:<10} {quantity:<10} ${price:<10.2f}" + "\n"

        cart_str += "\n" + "-" * 50
        cart_str += f"\n{'Total Cost':<30} ${sum(inventory[item] * quantity for item, quantity in buy_cart.items()):<10.2f}"
        # print(cart_str)

    return cart_str



def checkout():
    rm = ""
    if not buy_cart:
        print("Your cart is empty. Cannot proceed to checkout.")
        return
    
    total = sum(inventory[item] * quantity for item, quantity in buy_cart.items())
    print(f"Total amount due: ${total:.2f}")
    print("Thank you for shopping with us!")
    rm = "Thank you for shopping with us!"
    rm += f"\nTotal amount due: ${total:.2f}"
    buy_cart.clear()  # Clear the cart after checkout   
    return rm  # Return the cleared cart




if __name__ == "__main__":

    add_to_cart("Apple", 2)
    add_to_cart("Banana", 3)
    view_cart()

    remove_from_cart("Apple", 1)
    view_cart()

    checkout()
    view_cart()  # Should show empty cart after checkout
    print(f"{'Your Cart'.center(40)}")  # Centered title for the cart display
    print(f"{'Thank you for shopping!'.center(40)}")  # Centered thank you message
