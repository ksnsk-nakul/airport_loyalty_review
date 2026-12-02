import glob
import os
import duckdb
from pathlib import Path

db_path = Path("../data/nla_review.duckdb")
db_path.parent.mkdir(parents=True, exist_ok=True)

with duckdb.connect(str(db_path)) as con:
    print("Connected to DuckDB")
    for file_path in glob.glob("../data/raw/*.csv"):
        table_name = os.path.splitext(os.path.basename(file_path))[0].strip().lower().replace(' ', '_').replace("-", "_")
        con.execute(f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM '{file_path}'")
        print(f"Loaded table: {table_name}")

    con.close()
