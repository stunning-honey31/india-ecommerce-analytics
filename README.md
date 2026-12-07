# India E-Commerce Analytics

An interactive dashboard for exploring Indian e-commerce sales, built with Python, SQLite and Streamlit. Raw sales data is cleaned with pandas, stored in a normalized SQL database, queried through a service layer, and shown in a multipage Streamlit app.

**Live app:** Coming soon

![Overview](docs/overview.png)

## Features

- Sales overview with KPIs (orders, revenue, average order value) and a monthly revenue trend
- State filter on the home page
- Geography page: orders and revenue by state, with CSV download
- Products page: top categories and unit sales by size
- Fulfilment page: cancellation rate by fulfilment type
- Order search by order ID
- Parameterized SQL queries, cached results, and a pytest test suite

## Screenshots

| Geography | Products |
|---|---|
| ![Geography](docs/geography.png) | ![Products](docs/products.png) |

| Fulfilment | Order search |
|---|---|
| ![Fulfilment](docs/fulfilment.png) | ![Order search](docs/order_search.png) |

## Tech stack

Python, pandas, SQLite, Streamlit, Plotly, pytest

## Architecture

```mermaid
flowchart LR
    A[Raw CSV from Kaggle] --> B[Clean with pandas]
    B --> C[(SQLite database)]
    C --> D[Service layer: SQL queries]
    D --> E[Streamlit pages]
    D --> F[pytest tests]
```

```
india-ecommerce-analytics/
├── app.py            # home page
├── pages/            # other Streamlit pages
├── services/         # SQL query functions (no UI code)
├── db/               # clean_data.py, schema.sql, init_db.py, shop.db
├── tests/            # pytest tests
└── docs/             # screenshots
```

## Dataset

Amazon Sale Report (Amazon India), a public dataset by arpit2712 on [Kaggle](https://www.kaggle.com/datasets/arpit2712/amazonsalesreport), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data was cleaned and restructured into a relational database for this project (changes listed below).

Data cleaning decisions: Data cleaning decisions:
- Standardized column names to lowercase with underscores
- Converted order dates to a proper date format
- Removed duplicate rows
- Cleaned and standardized state names
- Kept cancelled orders in the data but excluded them from revenue calculations

## Database design

The flat CSV is split into three related tables: `orders` (one row per order), `products` (one row per SKU) and `order_items` (one row per item in an order), linked by foreign keys, with indexes on order date and ship state.

## Key insights

## Key insights

- Maharashtra has the most orders, with 17,980 completed orders (about 17% of all orders) and about ₹12.2 million in revenue. The top 5 states account for about 57% of all orders.
- T-shirt is the top revenue category, generating about ₹35.7 million (roughly half of total revenue), about 1.8 times the second-ranked category, Shirt, at ₹19.4 million.
- Merchant-fulfilled orders are cancelled more often than Amazon-fulfilled ones: about 17.6% of Merchant orders were cancelled, compared with about 12.9% for Amazon, a gap of nearly 5 percentage points.
- Overall, about 14.3% of the 120,229 orders in the dataset were cancelled.

## Run it locally

```bash
git clone https://github.com/stunning-honey31/india-ecommerce-analytics.git
cd india-ecommerce-analytics
python -m venv venv
venv\Scripts\activate          # Windows (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
streamlit run app.py
```

The repository includes the built database (`db/shop.db`), so the app runs straight away. To rebuild it from raw data, download the dataset into `data/raw/`, then run:

```bash
python db/clean_data.py
python db/init_db.py
```

## Run the tests

```bash
pip install pytest
pytest
```

## What I learned

I learned how to turn a flat CSV into a normalized SQL database with primary keys, foreign keys and indexes. I wrote parameterized queries to keep the SQL safe and organized them into a service layer separate from the Streamlit pages. I also learned to test database queries with pytest using an in-memory SQLite database, and to debug real errors such as mismatched column and function names.