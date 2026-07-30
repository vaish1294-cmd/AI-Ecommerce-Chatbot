import streamlit as st
from cart import get_cart, get_total


def checkout_page():

    st.header("🧾 Checkout")


    cart_items = get_cart()


    if not cart_items:

        st.warning("Your cart is empty!")
        return


    st.subheader("🛒 Order Summary")


    for item in cart_items:

        st.write(
            f"✅ {item['name']} - {item['price']}"
        )


    total = get_total()


    st.success(
        f"Total Amount: ${total:.2f}"
    )


    st.divider()


    st.subheader("Customer Details")


    name = st.text_input(
        "Enter your name"
    )


    address = st.text_area(
        "Enter delivery address"
    )


    if st.button("Place Order"):

        if name and address:

            st.success(
                f"🎉 Order placed successfully, {name}!"
            )

            st.write(
                "Your order will be delivered soon."
            )

        else:

            st.error(
                "Please fill all details."
            )