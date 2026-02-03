import os
import time
import pandas as pd

from utils.db_config import engine
from utils.log_config import get_logger
from utils.ingestion import ingest_db

DATA_DIR = "data"
logger = get_logger("inventory_ingest")

print("🛢 CONNECTED SUCCESSFULLY")
logger.info("Connected to database")

for file in os.listdir(DATA_DIR):

    if not file.endswith(".csv"):
        continue

    start = time.time()

    try:
        file_path = os.path.join(DATA_DIR, file)
        table_name = file.replace(".csv", "").lower()

        logger.info(f"Loading file: {file}")
        df = pd.read_csv(file_path)

        logger.info(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

        with engine.begin() as conn:
            ingest_db(df, table_name, conn)

    except Exception:
        logger.exception(f"Error processing file: {file}")

    total_time = (time.time() - start) / 60
    logger.info(f"Time taken for {file}: {total_time:.2f} minutes")

logger.info("All files ingested successfully")
print("🎉 ALL FILES DONE")


# import os
# import time
# import logging
# import pandas as pd

# from utils.db_config import engine
# from utils.log_config import get_logger

# logger = get_logger("ingestion")

# def ingest_db(df, table_name, conn=None):
#     """
#     Ingest a DataFrame into PostgreSQL.
#     Uses provided connection or falls back to engine.
#     """
#     try:
#         df.to_sql(
#             name=table_name,
#             con=conn if conn is not None else engine,
#             if_exists="append",
#             index=False,
#             chunksize=10000,
#             method="multi"
#         )
#         logger.info(f"Loaded table: {table_name}")

#     except Exception:
#         logger.exception(f"Failed loading table: {table_name}")
#         raise

# # ---------------- MAIN LOOP ----------------

# for file in os.listdir(DATA_DIR):

#     if not file.endswith(".csv"):
#         continue

#     start = time.time()

#     try:
#         file_path = os.path.join(DATA_DIR, file)
#         table_name = file.replace(".csv", "").lower()

#         print(f"\n📂 Loading file: {file}")
#         logger.info(f"Loading file: {file}")

#         df = pd.read_csv(file_path)

#         print(f"📊 Rows: {df.shape[0]}, Columns: {df.shape[1]}")
#         logger.info(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

#         ingest_db(df, table_name)

#     except Exception as e:
#         print(f"❌ Error processing file: {file}")
#         logger.exception(f"Error processing file: {file}")

#     end = time.time()
#     total_time = (end - start) / 60

#     print(f"⏱ Time taken for {file}: {total_time:.2f} minutes")
#     logger.info(f"Time taken for {file}: {total_time:.2f} minutes")

# print("\n🎉 ALL FILES DONE")
# logger.info("All files ingested successfully")