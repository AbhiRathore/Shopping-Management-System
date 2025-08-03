import gradio as gr
import pandas as pd
from backend import inventory, add_to_cart, remove_from_cart, view_cart, checkout

# Global cart variable to store cart items
print(f"{'Your inventory list'.center(40)}")
print(inventory)

cart = {}

def total_cost(cart_items):
    total = 0
    for item, quantity in cart_items.items():
        total += inventory[item] * quantity
    return f"Total: ${total:.2f}"

def gradio_interface(item_id,item_quantity_input, item_id_remove,item_quantity_remove):
    """
    Handles adding/removing items, displaying the cart, and calculating the total cost.

    Args:
        item_id (int): The product ID to add to the cart (if any).
        cart_index (int): The product ID to remove from the cart (if any).

    Returns:
        tuple: A tuple containing the updated cart display, add message, remove message, and total cost.
    """
    # global cart

    # Add item
    add_msg = ""
    if item_id:
        cart,add_msg = add_to_cart(item_id,item_quantity_input)
        # Update cart after adding
        # cart = add_to_cart(item_id,item_quantity_input)

    # Remove item
    remove_msg = ""
    if item_id_remove:
        cart,remove_msg = remove_from_cart(item_id_remove, item_quantity_remove)
        # Update cart after removing
        # cart = remove_from_cart(item_id_remove, item_quantity_remove)


    print(f"{'Your Cart'.center(40)}")  # Centered title for the cart display
    print(cart)

    # Display the cart and calculate total cost
    cart_display = view_cart(cart)
    cost_msg = total_cost(cart)

    return cart_display, add_msg, remove_msg, cost_msg
    cost_msg = total_cost(Your_Cart)

    return cart_display, add_msg, remove_msg, cost_msg

# Gradio interface creation
def launch_gradio():
    """
    Launches the Gradio interface for the fruit shopping cart system.
    """

    with gr.Blocks() as demo:
        gr.Markdown("### Fruit Shopping Cart System")

        gr.Markdown("#### Add or Remove Items from Your Cart")
        gr.Markdown("Enter the product name to add to the cart or the index ID to remove from the cart.")
        # inventory = display_cart(inventory)
        gr.Textbox(value=str(inventory), label="My Dictionary")
        with gr.Row():
            # item_id_input = gr.Number(label="Enter Product Name to Add to Cart", interactive=True)
            item_id_input = gr.Dropdown(choices=list(inventory.keys()), label="Select Item to Add", interactive=True)
            item_quantity_input = gr.Number(label="Enter Product quantity to Add to Cart", interactive=True)
            item_id_remove = gr.Dropdown(choices=list(inventory.keys()), label="Select Item to Add", interactive=True)
            item_quantity_remove = gr.Number(label="Enter Product quantity to Add to Cart", interactive=True)

        with gr.Row():
            add_button = gr.Button("Add to Cart")
            remove_button = gr.Button("Remove from Cart")

        cart_display_output = gr.Textbox(label="Your Cart", interactive=False)
        add_message_output = gr.Textbox(label="Add Item Message", interactive=False)
        remove_message_output = gr.Textbox(label="Remove Item Message", interactive=False)
        total_cost_output = gr.Textbox(label="Total Cost", interactive=False)

        # Add item button click behavior
        add_button.click(
            gradio_interface,
            inputs=[item_id_input, item_quantity_input,gr.Number(visible=False, value=0),gr.Number(visible=False, value=0)],  # Pass a hidden Number component for cart_index
            outputs=[cart_display_output, add_message_output, remove_message_output, total_cost_output]
        )

        # Remove item button click behavior
        remove_button.click(
            gradio_interface,
            inputs=[gr.Number(visible=False, value=0),gr.Number(visible=False, value=0), item_id_remove,item_quantity_remove],  # Pass a hidden Number component for item_id
            outputs=[cart_display_output, add_message_output, remove_message_output, total_cost_output]
        )

        gr.Button("Checkout").click(
            checkout,
            inputs=[],
            outputs=[remove_message_output]
        )


    demo.launch(debug=True)

# Run the Gradio interface
if __name__ == "__main__":
    launch_gradio()