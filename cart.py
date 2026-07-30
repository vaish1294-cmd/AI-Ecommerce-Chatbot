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
    total = 0.0

    for item in cart:
        price = item.get("price", 0)

        # If price is a string like "$999" or "$1,299"
        if isinstance(price, str):
            price = price.replace("$", "").replace(",", "").strip()

        try:
            total += float(price)
        except (ValueError, TypeError):
            # Ignore invalid prices
            continue

    return total