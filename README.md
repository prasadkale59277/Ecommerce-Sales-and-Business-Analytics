Skills: SQL · Python · ETL · Data Modeling · Tableau · Business Analytics

# Brazilian E-commerce Analytics Pipeline & Dashboard

## Project Overview

This project builds an end-to-end analytics pipeline using the **Olist Brazilian E-commerce dataset**.

It demonstrates a full analytics workflow:

**Raw Data → Python ETL → PostgreSQL → SQL Analytics Layer → Exported Analytics Datasets → Tableau Dashboards**

The goal of the project is to transform raw transactional data into **business-ready analytics dashboards** that support decision-making across sales, customer behavior, logistics performance, and product categories.

Key components include:

- Python-based ETL pipeline for data extraction, cleaning, and table-level transformation
- SQL analytical views for metric modeling and cross-table integration
- Exported analytics datasets for business intelligence reporting
- Tableau dashboards for interactive analysis of sales, customers, geography, delivery, and reviews

---

## Analytics Architecture

```text
Olist Raw Dataset (CSV)
        │
        ▼
Python ETL Pipeline
(extract.py → transform.py → load.py)
        │
        ▼
PostgreSQL Tables
(cleaned table-level data)
        │
        ▼
SQL Analytics Layer
(create_views.sql → analytics_queries.sql)
        │
        ▼
Exported Analytics Datasets
(export_analytics.py)
        │
        ▼
Tableau Dashboards
(5 dashboards / 13 CSV sources)
```

---

## Dashboard Preview

### Executive Overview
![Executive Overview](outputs/dashboard_screenshots/Executive_Overview.png)

### Category & Seller Performance
![Category & Seller](outputs/dashboard_screenshots/Category_Seller_Performance.png)

### Customer Geography
![Customer Geography](outputs/dashboard_screenshots/Customer_Geography.png)

### Payment Delivery & Reviews
![Payment Delivery](outputs/dashboard_screenshots/Payment_Delivery_Reviews.png)

### Customer Behavior & Value Analysis
![Customer Behavior](outputs/dashboard_screenshots/Customer_Behavior_Value_Analysis.png)

---

## Key Business Insights

Analysis of the dataset reveals several insights about the Brazilian e-commerce platform.

### Customer Behavior

- **~97% of customers place only one order**, indicating low repeat purchase behavior.
- A small segment of **high-value customers contributes disproportionately to total revenue**.

### Product & Category Performance

- **Health & Beauty** and **Watches & Gifts** generate the highest revenue.
- Some categories show **higher freight cost share**, impacting profitability.

### Geographic Distribution

- **São Paulo (SP)** dominates the platform in:
  - revenue
  - number of orders
  - number of customers.
- Business activity is concentrated in a few key states.

### Delivery & Customer Satisfaction

- **Late deliveries are strongly associated with lower review scores**.
- Orders delivered within **3–7 days tend to receive the highest ratings**.

### Payment Behavior

- **Credit cards dominate payment methods**.
- Orders with **higher installment counts are associated with higher order values**.

---

## Dataset

Dataset source:

**Kaggle – Brazilian E-Commerce Public Dataset by Olist**

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains transactional data from a Brazilian e-commerce platform, including:

- orders
- order items
- payments
- customer reviews
- customers
- sellers
- products
- category translation
- geolocation data

These tables capture the entire lifecycle of e-commerce transactions.

---

## Project Structure

```text
ecommerce-analytics-project/
│
├── data/
│   ├── raw/
│   │   └── (original Olist dataset CSV files)
│   └── processed/
│         └── (cleaned table-level CSV files)
│
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
│
├── sql/
│   ├── create_views.sql
│   └── analytics_queries.sql
│
├── outputs/
│   ├── export_analytics.py
│   ├── *.csv                     # exported analytics datasets
│   └── dashboard_screenshots/    # images used in README
│       └── *.png
│
├── tableau/
│   └── *.twb                     # Tableau dashboards
│
├── requirements.txt
└── README.md
```

---

## Data Pipeline

The project implements a layered ETL and analytics workflow.

### 1 Extract

`extract.py` reads the raw CSV files from the Olist dataset into Python dataframes.

### 2. Transform

`transform.py` applies table-level transformations to each dataset independently.

Key operations include:

- column name standardization
- timestamp conversion
- numeric type conversion
- duplicate removal
- missing value filtering
- derived field creation

Examples of derived fields include:

- `purchase_date`
- `purchase_month`
- `delivery_days`
- `carrier_days`
- `is_delivered`
- `is_late_delivery`
- `item_revenue`
- `item_total_value`

### 3. Load

`load.py` writes the transformed tables into PostgreSQL. This creates the cleaned relational tables used by the SQL analytics layer.

---

## SQL Analytics Layer

The SQL layer is defined in:

- `isql/create_views.sql`
- `isql/analytics_queries.sql`

### Analytical Views

`create_views.sql` creates the following views:

- `fact_sales`
- `payment_summary_by_order`
- `review_summary_by_order`
- `delivery_summary_by_order`
- `order_level_summary`
- `customer_order_summary`

These views are used to integrate cleaned tables and model business metrics at different analytical levels.

### Business Questions Covered

`analytics_queries.sql` defines queries for:

- monthly revenue trend
- category sales performance
- customer state sales
- seller performance
- freight share by category
- payment type summary
- installments vs order value
- review score distribution
- late delivery vs review score
- delivery time band vs review score
- repeat purchase distribution
- top high-value customers
- customer segmentation

---

## Analytics Dataset Export

The script:

```text
outputs/export_analytics.py
```

runs the SQL analytics layer and exports 13 aggregated CSV datasets for Tableau.

Generated outputs include:

- `monthly_revenue.csv`
- `category_sales.csv`
- `state_sales.csv`
- `seller_performance.csv`
- `freight_share_by_category.csv`
- `payment_summary.csv`
- `installments_analysis.csv`
- `review_distribution.csv`
- `review_delivery_summary.csv`
- `delivery_band_review.csv`
- `customer_repeat_purchase.csv`
- `top_customers.csv`
- `customer_segmentation.csv`

These datasets serve as the final visualization layer for the dashboards.

---

## Tableau Dashboards

The project includes 5 Tableau workbooks:

### Executive Overview

High-level KPIs and revenue trend analysis

### Category & Seller Performance

Category revenue, top sellers, and freight share analysis

### Customer Geography

Revenue, orders, and customer distribution by Brazilian state

### Payment Delivery & Reviews

Payment behavior, installments, delivery performance, and customer reviews

### Customer Behavior & Value Analysis

Repeat purchase distribution, customer segmentation, top customers, average order value, and review score by segment

---

## Setup & Installation

### Clone the repository

```bash
git clone git@github.com:YanjieShao/olist-ecommerce-analytics-pipeline.git
cd olist-ecommerce-analytics-pipeline
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Set up PostgreSQL

Create a PostgreSQL database, for example:

```sql
CREATE DATABASE ecommerce_db;
```

If your code uses a database URL environment variable, set it before running the pipeline:

```bash
export DATABASE_URL="postgresql://username:password@localhost:5432/ecommerce_db"
```

---

## How to Run the Project

### Step 1: Run the ETL pipeline

```bash
python etl/pipeline.py
```

### Step 2: Create analytical views

Run the SQL script:

```text
sql/create_views.sql
```

This creates the analytical views used by downstream queries.

### Step 3: Explore or run analytical queries

Use:

```text
sql/analytics_queries.sql
```

to inspect the main business questions and validate the analytics layer.

### Step 4: Export analytics datasets

```bash
python outputs/export_analytics.py
```

This generates the aggregated CSV files in:

```text
outputs/
```

### Step 5: Open Tableau dashboards

Open the Tableau workbooks in:

```text
tableau/
```

Each workbook uses the exported CSV files as data sources.
