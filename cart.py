cart = []


# Add product to cart
def add_to_cart(product):
    cart.append(product)


# Get all cart items
def get_cart():
    return cart


# Remove product from cart
def remove_from_cart(product_name):

    for item in cart:
        if item["name"] == product_name:
            cart.remove(item)
            break


# Calculate total price
def get_total():

    total = 0

    for item in cart:

        price = item["price"]

        # Remove $ symbol
        price = float(
            price.replace("$", "")
        )

        total += price

    return total