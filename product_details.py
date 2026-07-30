import streamlit as st
from cart import add_to_cart


def show_product_details(product):

    st.subheader(product["name"])

    st.write(
        product["description"]
    )


    st.write(
        "### Available Options:"
    )


    if "variants" in product:


        for variant in product["variants"]:

            st.write("---")


            st.write(
                f"🛒 {variant['name']}"
            )


            st.write(
                f"💰 Price: ${variant['price']}"
            )


            st.write(
                f"⭐ Rating: {variant['rating']}/5"
            )


            st.write(
                "Features:"
            )


            for feature in variant["features"]:

                st.write(
                    f"✅ {feature}"
                )



            if st.button(
                f"Add {variant['name']} to Cart",
                key=variant["name"]
            ):

                add_to_cart(
                    {
                        "name": variant["name"],
                        "price": variant["price"]
                    }
                )


                st.success(
                    f"{variant['name']} added to cart!"
                )


    else:

        st.write(
            f"💰 Price: ${product['price']}"
        )