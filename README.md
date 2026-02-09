# Vendor Performance Analysis 📊

### Overview
The **Vendor Performance Analysis** project is an end-to-end data analytics and data engineering workflow designed to evaluate vendor efficiency, profitability, and contribution to overall business performance.

The project ingests raw CSV datasets into a database, performs data cleaning and transformation, generates analytical summaries, and visualizes key business insights using Python and SQL.

---

## Project Objectives
- Analyze vendor purchase and sales performance
- Identify high-performing and underperforming vendors
- Measure profitability, margins, and stock turnover
- Understand the impact of bulk purchasing and freight costs
- Build a reusable ingestion and logging framework

---

## Project Structure
```

VendorPerformanceAnalysis/
├── dataset/                     # Raw CSV data files
│   ├── begin_inventory.csv
│   ├── end_inventory.csv
│   ├── purchases.csv
│   ├── purchase_prices.csv
│   ├── sales.csv
│   └── vendor_invoice.csv
│
├── scripts/                     # Executable scripts
│   ├── ingest_data.py           # Load CSVs into database
│   └── get_vendor_summary.py    # Vendor performance aggregation
│
├── utils/                       # Reusable utilities
│   ├── db_config.py             # Database connection
│   ├── ingestion.py             # Generic ingestion function
│   └── log_config.py            # Logging configuration
│
├── chart_images/                # Generated charts & visualizations
│
├── logs/                        # Execution logs
│   ├── ingestion.log
│   ├── inventory_ingest.log
│   └── vendor_summary.log
│
├── ExploratoryDataAnalysis.ipynb
├── VendorPerformanceAnalysis.ipynb
├── inventory.ipynb
├── .gitignore
└── README.md

````

---

## Tech Stack
- **Python** (pandas, SQLAlchemy, logging)
- **SQL** (CTEs, aggregations, joins)
- **PostgreSQL** (or compatible relational database)
- **Jupyter Notebook** (EDA & visualization)
- **Matplotlib / Seaborn** (charts)
- **Git** (version control)

---

## Data Pipeline Flow
1. **CSV Ingestion**
   - Raw data loaded from `dataset/`
   - Tables created dynamically in the database
   - Logged ingestion with row counts and timing

2. **Data Transformation**
   - SQL-based aggregation using CTEs
   - Vendor-level purchase, sales, and freight summaries

3. **Metric Engineering**
   - Gross Profit
   - Profit Margin (%)
   - Stock Turnover
   - Sales-to-Purchase Ratio

4. **Analytics & Visualization**
   - Vendor contribution analysis
   - Margin vs volume analysis
   - Distribution plots and correlation heatmaps

---

## Key Scripts

### `ingest_data.py`
- Reads all CSV files from `dataset/`
- Automatically maps filenames to table names
- Uses chunked inserts for performance
- Logs ingestion details and execution time

Run:
```bash
python scripts/ingest_data.py
````

---

### `get_vendor_summary.py`

* Aggregates vendor performance using SQL
* Cleans and enriches the data with business metrics
* Loads final summary into `vendor_sales_summary` table

Run:

```bash
python scripts/get_vendor_summary.py
```

---

## Key Metrics Calculated

* **GrossProfit** = TotalSalesDollars − TotalPurchaseDollars
* **ProfitMargin (%)**
* **StockTurnOver** = TotalSalesQuantity / TotalPurchaseQuantity
* **SalesToPurchaseRatio**

---

## Visual Insights

Charts are saved automatically in `chart_images/`, including:

* Vendor contribution to total purchases
* Top vendors by sales
* Profit margin distributions
* Bulk purchasing impact on unit price
* Correlation heatmaps

---

## Logging

All scripts use structured logging:

* Execution time tracking
* Error handling with stack traces
* Separate log files for ingestion and analysis jobs

Logs location:

```
logs/
```

---

## How to Run the Project

1. Clone the repository
2. Configure database credentials in `utils/db_config.py`
3. Install dependencies
4. Run ingestion script
5. Run vendor summary script
6. Explore notebooks for insights

---

## Future Enhancements

* Automate pipeline using Airflow
* Add unit tests for ingestion and transformation
* Build a dashboard using Power BI / Tableau
* Add incremental ingestion logic
* Optimize queries with indexing

---


🎉 *This project demonstrates real-world data ingestion, transformation, analytics, and logging practices suitable for production-grade analytics pipelines.*
