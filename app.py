import streamlit as st
import pandas as pd
import plotly.express as px

from api import fetch_api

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
        "AI Chatbot",
        "API Connection Test"
    ]
)
if page == "API Connection Test":

    st.title("API Connection Test")

    if st.button("Test Redshift Connection"):

        result = fetch_api("health")

        if result:
            st.success("Connected to Redshift successfully!")

            st.json(result)
        else:
            st.error("Connection failed. Check API settings.")
# Page content

if page == "Overview":

    st.title("Business Overview")
    st.markdown("### E-commerce Analytics Dashboard")

    # Fetch overview data
    overview = fetch_api("overview")

    if overview:

        # KPI Cards
        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Revenue",
            f"₹{float(overview['total_revenue']):,.2f}"
        )

        col2.metric(
            "Total Orders",
            f"{int(overview['total_orders']):,}"
        )

        col3.metric(
            "Total Customers",
            f"{int(overview['total_customers']):,}"
        )

        col4.metric(
            "Total Products",
            f"{int(overview['total_products']):,}"
        )

    else:
        st.error("Unable to load overview data.")

    st.divider()

    # Fetch sales data
    sales = fetch_api("sales")

    if sales:

        st.subheader("Monthly Sales Trend")

        monthly_data = pd.DataFrame(sales["monthly_sales"])

        if not monthly_data.empty:

            monthly_data["month_date"] = pd.to_datetime(
                dict(
                     year=monthly_data["year"].astype(int),
                      month=monthly_data["month"].astype(int),
                      day=1
                )
            )

            monthly_data = monthly_data.sort_values("month_date")

            fig = px.line(
    monthly_data,
    x="month_date",
    y="revenue",
    markers=True,
    title="Monthly Revenue",
    labels={
        "month_date": "Month",
        "revenue": "Revenue (₹)"
    }
)

fig.update_layout(
    xaxis=dict(
        tickformat="%b %Y",
        title="Month"
    ),
    yaxis_title="Revenue (₹)"
)

st.plotly_chart(fig, use_container_width=True)

        st.subheader("Category-wise Revenue")

        category_data = pd.DataFrame(sales["category_sales"])

        if not category_data.empty:

            fig = px.bar(
                category_data,
                x="category",
                y="revenue",
                color="category",
                title="Revenue by Product Category"
            )

            st.plotly_chart(fig, use_container_width=True)

        st.metric(
            "Average Order Value",
            f"₹{float(sales['average_order_value']):,.2f}"
        )

    else:
        st.error("Unable to load sales analytics.")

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
