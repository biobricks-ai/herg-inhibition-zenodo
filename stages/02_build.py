import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os
import re

input_path = "download/hERG_dataset.csv"
output_path = "brick/data.parquet"

os.makedirs("brick", exist_ok=True)

# Read CSV
df = pd.read_csv(input_path)

# Normalize column names
def normalize_col(col):
    col = col.lower()
    col = re.sub(r'[^a-z0-9]', '_', col)
    col = re.sub(r'_+', '_', col)
    return col.strip('_')

df.columns = [normalize_col(c) for c in df.columns]

# Rename known columns if needed to match standard ontologies or just keep normalized
# source_id, smiles, pic50, used_as are fine.

# Ensure 'smiles' column exists
if 'smiles' not in df.columns:
    raise ValueError(f"No SMILES column found. Columns: {df.columns}")

# Convert to parquet
table = pa.Table.from_pandas(df)
pq.write_table(table, output_path)

print(f"Built brick at {output_path} with {len(df)} records")
