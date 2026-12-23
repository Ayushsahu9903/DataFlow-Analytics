# DataFlow Analytics

**E-commerce Data Analytics Dashboard and AI-powered SQL Assistant**

DataFlow Analytics is an interactive analytics platform built using Streamlit and Amazon Redshift. It provides business insights from an e-commerce data warehouse and enables users to explore business data through dashboards and natural-language questions.

## Project Architecture

```text
DataFlow MERN Application
        |
        v
Amazon RDS PostgreSQL
        |
        v
AWS Glue ETL Pipeline
        |
        v
Amazon S3
Bronze → Silver → Gold
        |
        v
Amazon Redshift
        |
        v
Streamlit Analytics Dashboard
        |
        v
AI-powered SQL Chatbot
```

## Technology Stack

| Component | Technology |
|---|---|
| Dashboard | Streamlit |
| Programming Language | Python |
| Data Processing | Pandas |
| Data Visualization | Plotly |
| Data Warehouse | Amazon Redshift |
| Database Connectivity | Psycopg2 |
| Cloud Storage | Amazon S3 |
| ETL | AWS Glue |
| Version Control | Git and GitHub |
| Deployment | Streamlit Community Cloud |

## Dashboard Modules

- **Overview:** Business KPIs, revenue analysis and order trends.
- **Customers:** Customer information and customer analytics.
- **Products:** Product performance and category analysis.
- **Orders:** Order records, order values and order details.
- **Payments:** Payment methods and payment status analysis.
- **AI Chatbot:** Natural-language questions converted into SQL queries and executed against Amazon Redshift.

## Data Warehouse – Star Schema

The analytics warehouse contains five Gold tables:

### Dimension Tables
- `dim_customer`
- `dim_product`
- `dim_date`
- `dim_payment`

### Fact Table
- `fact_sales`

The fact table stores sales transaction information and connects to the dimension tables through surrogate keys.

## Project Structure

```text
DataFlow-Analytics/
│
├── app.py
├── db_connection.py
├── requirements.txt
├── README.md
│
└── .streamlit/
    └── secrets.toml
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/DataFlow-Analytics.git

cd DataFlow-Analytics
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Security

- Redshift credentials are stored using Streamlit Secrets.
- Database access will be restricted to read-only analytical queries.
- Generated SQL will be validated before execution.
- Database credentials and sensitive configuration files must never be committed to GitHub.

## Deployment

The application is intended to be deployed using [Streamlit Community Cloud](https://streamlit.io/cloud).

## Project Status

**Currently in development.**

The AWS data engineering pipeline and Redshift star schema have been created. Dashboard integration, business analytics and the AI-powered SQL chatbot are being developed.

---

**DataFlow Analytics**  
*Turning e-commerce data into meaningful business insights.*
