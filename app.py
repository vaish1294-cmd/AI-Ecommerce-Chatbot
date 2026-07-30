import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

from products import products
from cart import (
    add_to_cart,
    get_cart,
    remove_from_cart,
    get_total
)
from product_details import show_product_details
from checkout import checkout_page


# -------------------------
# Gemini API Setup
# -------------------------

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("❌ GOOGLE_API_KEY not found")
    st.stop()


client = genai.Client(
    api_key=api_key
)



# -------------------------
# Page Configuration
# -------------------------

st.set_page_config(
    page_title="AI E-Commerce Chatbot",
    page_icon="🛍️",
    layout="wide"
)



st.title("🛍️ AI E-Commerce Chatbot")
st.write(
    "Your AI-powered shopping assistant"
)



# -------------------------
# Products Section
# -------------------------

st.header("🛒 Our Products")


search = st.text_input(
    "🔍 Search Product"
)


categories = [
    "All",
    "Gaming",
    "Accessories",
    "Wearables"
]


selected_category = st.selectbox(
    "📂 Category",
    categories
)



filtered_products = []


for product in products:

    name_match = (

        search.lower() in product["name"].lower()

        if search

        else True

    )


    category_match = (

        selected_category == "All"

        or product["category"] == selected_category

    )


    if name_match and category_match:

        filtered_products.append(product)




# -------------------------
# Product Cards
# -------------------------

col1, col2 = st.columns(2)


for i, product in enumerate(filtered_products):


    with (col1 if i % 2 == 0 else col2):


        st.subheader(
            product["name"]
        )


        st.write(
            f"💰 Price: ${product['price']}"
        )


        st.write(
            f"⭐ Rating: {product['rating']}/5"
        )


        st.write(
            f"📂 Category: {product['category']}"
        )


        st.write(
            product["description"]
        )



        if st.button(
            "🛒 Add to Cart",
            key=f"add_{i}"
        ):

            add_to_cart(product)

            st.success(
                "Added to cart!"
            )



        if st.button(
            "🔍 View Details",
            key=f"details_{i}"
        ):

            show_product_details(product)



        st.divider()





# -------------------------
# Cart Section
# -------------------------

st.header(
    "🛍️ Your Cart"
)


cart_items = get_cart()



if cart_items:


    for item in cart_items:


        c1, c2 = st.columns([3,1])


        with c1:

            st.write(
                f"✅ {item['name']} - ${item['price']}"
            )



        with c2:


            if st.button(
                "❌ Remove",
                key=f"remove_{item['name']}"
            ):


                remove_from_cart(
                    item["name"]
                )


                st.rerun()



    st.success(
        f"Total: ${get_total():.2f}"
    )



    if st.button(
        "💳 Go To Checkout"
    ):

        checkout_page()



else:


    st.info(
        "Your cart is empty"
    )





# -------------------------
# AI Shopping Assistant
# -------------------------

st.header(
    "🤖 AI Shopping Assistant"
)



if "messages" not in st.session_state:

    st.session_state.messages = []




for message in st.session_state.messages:


    with st.chat_message(
        message["role"]
    ):


        st.write(
            message["content"]
        )




user_input = st.chat_input(
    "Ask about products..."
)




if user_input:


    st.session_state.messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )



    with st.chat_message("user"):

        st.write(
            user_input
        )




    product_info = ""



    for product in products:


        product_info += f"""

Product Name: {product['name']}
Price: ${product['price']}
Category: {product['category']}
Rating: {product['rating']}/5
Description: {product['description']}

"""





    prompt = f"""

You are an expert AI E-Commerce Shopping Assistant.

Available Products:

{product_info}


Your responsibilities:

- Recommend the best products.
- Help customers choose products.
- Compare products.
- Suggest products based on budget.
- Explain why a product is suitable.


Rules:

1. Recommend ONLY available products.

2. If user asks:
"Which mouse is best?"
Explain the best mouse with:
- Name
- Price
- Rating
- Features
- Reason


3. If user asks:
"Best product under $50"
Show products below $50.


4. If user asks:
"Best gaming product"
Recommend Gaming category products.


5. If user asks:
"Compare products"
Give simple comparison.


6. Always answer politely like an online shopping assistant.


Customer Question:

{user_input}

"""



    try:


        response = client.models.generate_content(

            model="gemini-flash-latest",

            contents=prompt

        )


        answer = response.text



    except Exception as e:


        answer = f"❌ Error: {e}"





    with st.chat_message("assistant"):


        st.write(
            answer
        )



    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )