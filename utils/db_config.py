from sqlalchemy import create_engine

DB_URL = "postgresql+psycopg2://kshitijsingh@localhost:5432/vendor_analysis"
engine = create_engine(DB_URL)
