from utils.db_config import engine
from utils.log_config import get_logger

logger = get_logger("ingestion")

def ingest_db(df, table_name, conn=None):
    """
    Ingest a DataFrame into PostgreSQL.
    Uses provided connection or falls back to engine.
    """
    try:
        df.to_sql(
            name=table_name,
            con=conn if conn is not None else engine,
            if_exists="replace",
            index=False,
            chunksize=10000,
            method="multi"
        )
        logger.info(f"Loaded table: {table_name}")

    except Exception:
        logger.exception(f"Failed loading table: {table_name}")
        raise
