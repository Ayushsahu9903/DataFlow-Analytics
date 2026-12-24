
import streamlit as st
import pandas as pd
import plotly.express as px

from api import fetch_api,post_chatbot_question


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DataFlow Analytics",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_value(data, *keys, default=0):
    """Get the first available value from a dictionary."""
    for key in keys:
        if isinstance(data, dict) and key in data:
            return data[key]
    return default


def get_list(data, *keys):
    """Get the first available list from an API response."""
    for key in keys:
        if isinstance(data, dict) and isinstance(data.get(key), list):
            return data[key]
    return []


def show_table(data, title):
    """Display API records as a table."""
    if data:
        st.subheader(title)
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info(f"No data available for {title}.")


def show_bar_chart(data, x, y, title):
    """Display a bar chart."""
    if not data:
        st.info(f"No data available for {title}.")
        return

    df = pd.DataFrame(data)

    if x in df.columns and y in df.columns:
        fig = px.bar(
            df,
            x=x,
            y=y,
            color=x,
            title=title
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        show_table(data, title)


def show_pie_chart(data, names, values, title):
    """Display a pie chart."""
    if not data:
        st.info(f"No data available for {title}.")
        return

    df = pd.DataFrame(data)

    if names in df.columns and values in df.columns:
        fig = px.pie(
            df,
            names=names,
            values=values,
            title=title,
            hole=0.4
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        show_table(data, title)


def show_monthly_chart(data, title, value_column="revenue"):
    """Display monthly data using separate year and month fields."""

    if not data:
        st.info(f"No data available for {title}.")
        return

    df = pd.DataFrame(data)

    if "year" in df.columns and "month" in df.columns:

        df["month_date"] = pd.to_datetime(
            dict(
                year=pd.to_numeric(df["year"]),
                month=pd.to_numeric(df["month"]),
                day=1
            ),
            errors="coerce"
        )

        df = df.dropna(subset=["month_date"])
        df = df.sort_values("month_date")

        if value_column in df.columns:

            fig = px.line(
                df,
                x="month_date",
                y=value_column,
                markers=True,
                title=title
            )

            fig.update_layout(
                xaxis_title="Month",
                yaxis_title=value_column.replace("_", " ").title(),
                xaxis=dict(tickformat="%b %Y")
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            show_table(data, title)

    else:
        show_table(data, title)


def show_summary_metrics(summary, fields):
    """Display metrics in columns."""

    if not isinstance(summary, dict):
        return

    columns = st.columns(len(fields))

    for column, (label, possible_keys, prefix) in zip(columns, fields):

        value = get_value(summary, *possible_keys, default=0)

        try:
            if prefix == "currency":
                display_value = f"₹{float(value):,.2f}"
            else:
                display_value = f"{float(value):,.0f}"
        except (ValueError, TypeError):
            display_value = str(value)

        column.metric(label, display_value)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("DataFlow Analytics")

st.sidebar.markdown(
    "E-commerce Data Engineering Project"
)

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

st.sidebar.divider()

st.sidebar.caption(
    "Data source: Amazon Redshift"
)


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.title("DataFlow E-commerce Analytics Platform")

st.markdown(
    "Explore your business data stored in Amazon Redshift."
)


# ==================================================
# 1. OVERVIEW PAGE
# ==================================================

if page == "Overview":

    st.header("Business Overview")

    overview = fetch_api("overview")

    if overview:

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Revenue",
            f"₹{float(overview.get('total_revenue', 0)):,.2f}"
        )

        col2.metric(
            "Total Orders",
            f"{int(overview.get('total_orders', 0)):,}"
        )

        col3.metric(
            "Total Customers",
            f"{int(overview.get('total_customers', 0)):,}"
        )

        col4.metric(
            "Total Products",
            f"{int(overview.get('total_products', 0)):,}"
        )

    else:
        st.error("Unable to load overview information.")

    st.divider()

    sales = fetch_api("sales")

    if sales:

        st.subheader("Monthly Sales Trend")

        monthly_data = get_list(
            sales,
            "monthly_sales"
        )

        show_monthly_chart(
            monthly_data,
            "Monthly Revenue",
            "revenue"
        )

        st.divider()

        st.subheader("Category-wise Revenue")

        category_data = get_list(
            sales,
            "category_sales"
        )

        show_bar_chart(
            category_data,
            "category",
            "revenue",
            "Revenue by Product Category"
        )

        st.divider()

        aov = sales.get("average_order_value", 0)

        st.metric(
            "Average Order Value",
            f"₹{float(aov):,.2f}"
        )

    else:
        st.error("Unable to load sales information.")


# ==================================================
# 2. CUSTOMERS PAGE
# ==================================================

elif page == "Customers":

    st.header("Customer Analytics")

    customers = fetch_api("customers")

    if customers:

        summary = customers.get("summary", customers)

        show_summary_metrics(
            summary,
            [
                (
                    "Total Customers",
                    ["total_customers", "customer_count"],
                    "number"
                ),
                (
                    "Total Countries",
                    ["total_countries", "country_count"],
                    "number"
                )
            ]
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            country_data = get_list(
                customers,
                "country_distribution"
            )

            if country_data:
                df = pd.DataFrame(country_data)

                name_col = next(
                    (c for c in ["country", "name"] if c in df.columns),
                    None
                )

                value_col = next(
                    (c for c in ["customer_count", "count", "total_customers"]
                     if c in df.columns),
                    None
                )

                if name_col and value_col:
                    show_pie_chart(
                        country_data,
                        name_col,
                        value_col,
                        "Customers by Country"
                    )
                else:
                    show_table(country_data, "Country Distribution")

        with col2:

            gender_data = get_list(
                customers,
                "gender_distribution"
            )

            if gender_data:
                df = pd.DataFrame(gender_data)

                name_col = next(
                    (c for c in ["gender", "name"] if c in df.columns),
                    None
                )

                value_col = next(
                    (c for c in ["customer_count", "count", "total_customers"]
                     if c in df.columns),
                    None
                )

                if name_col and value_col:
                    show_pie_chart(
                        gender_data,
                        name_col,
                        value_col,
                        "Customer Gender Distribution"
                    )
                else:
                    show_table(gender_data, "Gender Distribution")

        st.divider()

        top_customers = get_list(
            customers,
            "top_customers"
        )

        show_table(
            top_customers,
            "Top 10 Customers by Revenue"
        )

    else:
        st.error("Unable to load customer analytics.")


# ==================================================
# 3. PRODUCTS PAGE
# ==================================================

elif page == "Products":

    st.header("Product Analytics")

    products = fetch_api("products")

    if products:

        summary = products.get("summary", products)

        show_summary_metrics(
            summary,
            [
                (
                    "Total Products",
                    ["total_products", "product_count"],
                    "number"
                ),
                (
                    "Total Categories",
                    ["total_categories", "category_count"],
                    "number"
                ),
                (
                    "Total Stock",
                    ["total_stock", "total_stock_quantity"],
                    "number"
                )
            ]
        )

        st.divider()

        category_data = get_list(
            products,
            "category_performance"
        )

        st.subheader("Category Performance")

        if category_data:

            df = pd.DataFrame(category_data)

            if "category" in df.columns and "revenue" in df.columns:

                fig = px.bar(
                    df,
                    x="category",
                    y="revenue",
                    color="category",
                    title="Revenue by Category"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                show_table(category_data, "Category Performance")

            show_table(
                category_data,
                "Category Performance Details"
            )

        st.divider()

        top_products = get_list(
            products,
            "top_products"
        )

        show_table(
            top_products,
            "Top 10 Products by Revenue"
        )

    else:
        st.error("Unable to load product analytics.")


# ==================================================
# 4. ORDERS PAGE
# ==================================================

elif page == "Orders":

    st.header("Order Analytics")

    orders = fetch_api("orders")

    if orders:

        summary = orders.get("summary", orders)

        show_summary_metrics(
            summary,
            [
                (
                    "Total Orders",
                    ["total_orders", "order_count"],
                    "number"
                ),
                (
                    "Total Revenue",
                    ["total_revenue", "revenue"],
                    "currency"
                ),
                (
                    "Average Order Value",
                    ["average_order_value", "aov"],
                    "currency"
                )
            ]
        )

        st.divider()

        monthly_data = get_list(
            orders,
            "monthly_trends",
            "monthly_orders",
            "monthly_order_trends"
        )

        show_monthly_chart(
            monthly_data,
            "Monthly Order Trends",
            "order_count"
        )

        st.divider()

        status_data = get_list(
            orders,
            "payment_status_distribution",
            "status_distribution"
        )

        if status_data:

            df = pd.DataFrame(status_data)

            name_col = next(
                (c for c in ["payment_status", "status"] if c in df.columns),
                None
            )

            value_col = next(
                (c for c in ["order_count", "count", "total_orders"]
                 if c in df.columns),
                None
            )

            if name_col and value_col:
                show_pie_chart(
                    status_data,
                    name_col,
                    value_col,
                    "Payment Status Distribution"
                )
            else:
                show_table(status_data, "Payment Status Distribution")

    else:
        st.error("Unable to load order analytics.")


# ==================================================
# 5. PAYMENTS PAGE
# ==================================================

elif page == "Payments":

    st.header("Payment Analytics")

    payments = fetch_api("payments")

    if payments:

        summary = payments.get("summary", payments)

        show_summary_metrics(
            summary,
            [
                (
                    "Total Payments",
                    ["total_payments", "payment_count"],
                    "number"
                ),
                (
                    "Transaction Amount",
                    ["total_transaction_amount", "total_amount",
                     "transaction_amount"],
                    "currency"
                )
            ]
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            status_data = get_list(
                payments,
                "status_distribution",
                "payment_status_distribution"
            )

            if status_data:

                df = pd.DataFrame(status_data)

                name_col = next(
                    (c for c in ["payment_status", "status"] if c in df.columns),
                    None
                )

                value_col = next(
                    (c for c in ["payment_count", "count", "total_payments"]
                     if c in df.columns),
                    None
                )

                if name_col and value_col:
                    show_pie_chart(
                        status_data,
                        name_col,
                        value_col,
                        "Payment Status"
                    )
                else:
                    show_table(status_data, "Payment Status")

        with col2:

            method_data = get_list(
                payments,
                "method_distribution",
                "payment_method_distribution"
            )

            if method_data:

                df = pd.DataFrame(method_data)

                name_col = next(
                    (c for c in ["payment_method", "method"] if c in df.columns),
                    None
                )

                value_col = next(
                    (c for c in ["payment_count", "count", "total_payments"]
                     if c in df.columns),
                    None
                )

                if name_col and value_col:
                    show_pie_chart(
                        method_data,
                        name_col,
                        value_col,
                        "Payment Methods"
                    )
                else:
                    show_table(method_data, "Payment Methods")

        st.divider()

        monthly_data = get_list(
            payments,
            "monthly_trends",
            "monthly_payments"
        )

        show_monthly_chart(
            monthly_data,
            "Monthly Payment Trends",
            "transaction_amount"
        )

    else:
        st.error("Unable to load payment analytics.")



# ==================================================
# 6. AI CHATBOT PAGE
# ==================================================

elif page == "AI Chatbot":

    st.header("DataFlow AI Assistant")

    st.markdown(
        """
        Ask questions and get AI-generated answers
        using Google Gemini.
        """
    )

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Clear chat button
    col1, col2 = st.columns([5, 1])

    with col2:
        if st.button("Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()

    # Display previous conversation
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input(
        "Ask a question about your business data..."
    )

    if prompt:

        # Save user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        # Get response from Gemini through Express API
        with st.chat_message("assistant"):

            with st.spinner("Analyzing your business data..."):
        
                result = post_chatbot_question(prompt)
        
                if isinstance(result, dict):
        
                    answer = result.get(
                        "answer",
                        "No answer generated."
                    )
        
                    st.markdown(answer)
        
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })
        
                elif isinstance(result, str):
        
                    st.markdown(result)
        
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": result
                    })
        
                else:
        
                    st.warning(
                        "Unable to generate a response. Please try again."
                    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "DataFlow Analytics | Powered by Streamlit, "
    "Amazon Redshift and AWS Data Engineering"
)
