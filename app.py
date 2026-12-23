
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="DataFlow Analytics",
    page_icon="📊",
    layout="wide"
)

# Dashboard heading
st.title("DataFlow Analytics Dashboard")

st.markdown("""
Welcome to the DataFlow E-commerce Analytics Platform.

Explore your business data stored in Amazon Redshift.
""")

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Overview",
        "Customers",
        "Products",
        "Orders",
        "Payments",
        "AI Chatbot"
    ]
)

# Page content
if page == "Overview":
    st.header("Business Overview")
    st.info("Dashboard metrics will appear here.")

elif page == "Customers":
    st.header("Customer Analytics")
    st.info("Customer information will appear here.")

elif page == "Products":
    st.header("Product Analytics")
    st.info("Product information will appear here.")

elif page == "Orders":
    st.header("Order Analytics")
    st.info("Order information will appear here.")

elif page == "Payments":
    st.header("Payment Analytics")
    st.info("Payment information will appear here.")

elif page == "AI Chatbot":
    st.header("DataFlow AI Assistant")
    st.info("Natural language SQL chatbot will be added here.")
