import awswrangler as wr
import pandas as pd

s3_bucket = "athena-sql-examples-huge-head-li"
database = "athena_sql_examples_database"
table = "array_agg_example"


def get_example_dataframe():
    data = {
        "student": ["Song", "Song", "Song", "Song", "Song", "Trump", "Trump"],
        "year": ["2026", "2026", "2027", "2027", "2027", "2026", "2026"],
        "class": ["Engish", "Math", "Engish", "Math", "Math", "Politics", "War"]
    }

    return pd.DataFrame(data=data)


df = get_example_dataframe()
df = df.convert_dtypes(dtype_backend="pyarrow")
df.info()

wr.s3.to_parquet(
    df=df,
    path=f"s3://{s3_bucket}/{database}/{table}",
    dataset=True,
    database=database,
    table=table,
    mode="overwrite"
)

print("Done")
