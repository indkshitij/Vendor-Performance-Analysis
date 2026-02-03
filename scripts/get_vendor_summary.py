import os
import time
import pandas as pd

from utils.db_config import engine
from utils.log_config import get_logger
from utils.ingestion import ingest_db

# ---------------- CONFIG ----------------

DATA_DIR = "data"
# logger = get_logger("vendor_summary")
logger = get_logger("vendor_summary")


# ---------------- FUNCTIONS ----------------

def create_vendor_summary(conn):
    """
    Create vendor sales summary using SQL CTEs
    """
    try:
        logger.info("Creating vendor sales summary from database")

        query = """
        WITH FreightSummary AS (
            SELECT
                "VendorNumber",
                SUM("Freight") AS "TotalFreight"
            FROM vendor_invoice
            GROUP BY "VendorNumber"
        ),
        PurchaseSummary AS (
            SELECT
                p."VendorNumber",
                p."VendorName",
                p."Brand",
                p."Description",
                p."PurchasePrice",
                pp."Price" AS "ActualPrice",
                pp."Volume",
                SUM(p."Quantity") AS "TotalPurchaseQuantity",
                SUM(p."Dollars") AS "TotalPurchaseDollars"
            FROM purchases p
            JOIN purchase_prices pp
                ON p."Brand" = pp."Brand"
               AND p."VendorNumber" = pp."VendorNumber"
            WHERE p."PurchasePrice" > 0
            GROUP BY
                p."VendorNumber",
                p."VendorName",
                p."Brand",
                p."Description",
                p."PurchasePrice",
                pp."Volume",
                pp."Price"
        ),
        SalesSummary AS (
            SELECT
                "VendorNo" AS "VendorNumber",
                "Brand",
                SUM("SalesQuantity") AS "TotalSalesQuantity",
                SUM("SalesDollars") AS "TotalSalesDollars",
                SUM("SalesPrice") AS "TotalSalesPrice",
                SUM("ExciseTax") AS "TotalExciseTax"
            FROM sales
            GROUP BY "VendorNo", "Brand"
        )
        SELECT
            ps.*,
            ss."TotalSalesDollars",
            ss."TotalSalesQuantity",
            ss."TotalExciseTax",
            ss."TotalSalesPrice",
            fs."TotalFreight" AS "FreightCost"
        FROM PurchaseSummary ps
        LEFT JOIN SalesSummary ss
            ON ps."VendorNumber" = ss."VendorNumber"
           AND ps."Brand" = ss."Brand"
        LEFT JOIN FreightSummary fs
            ON ps."VendorNumber" = fs."VendorNumber"
        ORDER BY ps."TotalPurchaseDollars" DESC
        """

        df = pd.read_sql(query, conn)
        logger.info(f"Vendor summary created: {df.shape}")
        return df

    except Exception:
        logger.exception("Failed to create vendor sales summary")
        raise


def clean_data(df):
    """
    Clean and enrich vendor summary data
    """
    try:
        logger.info("Cleaning vendor summary data")

        df["Volume"] = df["Volume"].astype(float)
        df["TotalPurchaseQuantity"] = df["TotalPurchaseQuantity"].astype("int64")
        df["VendorName"] = df["VendorName"].str.strip()
        df["Description"] = df["Description"].str.strip()

        # Business metrics
        df["GrossProfit"] = df["TotalSalesDollars"] - df["TotalPurchaseDollars"]
        df["ProfitMargin"] = (df["GrossProfit"] / df["TotalSalesDollars"]) * 100
        df["StockTurnOver"] = df["TotalSalesQuantity"] / df["TotalPurchaseQuantity"]
        df["SalesToPurchaseRatio"] = df["TotalSalesDollars"] / df["TotalPurchaseDollars"]

        logger.info("Data cleaning completed")
        return df

    except Exception:
        logger.exception("Data cleaning failed")
        raise


# ---------------- MAIN ----------------

if __name__ == "__main__":

    start_time = time.time()
    logger.info("Vendor summary job started")

    try:
        with engine.begin() as conn:
            logger.info("Connected to database")

            summary_df = create_vendor_summary(conn)
            logger.info(summary_df.head().to_string())

            clean_df = clean_data(summary_df)
            logger.info(clean_df.head().to_string())

            ingest_db(clean_df, "vendor_sales_summary", conn)
            logger.info("Vendor summary data ingested successfully")

    except Exception:
        logger.exception("Vendor summary job failed")

    finally:
        total_time = (time.time() - start_time) / 60
        logger.info(f"Job completed in {total_time:.2f} minutes")
        print("🎉 Vendor summary job finished")
