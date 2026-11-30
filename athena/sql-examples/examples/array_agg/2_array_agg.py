import boto3
from athena_client import AthenaClient
import pandas as pd

s3_bucket = "athena-sql-examples-huge-head-li"
database = "athena_sql_examples_database"
table = "array_agg_example"

athena_client = AthenaClient(f"s3://{s3_bucket}/athena/")

# 1_array_agg:
print("1_array_agg:")
sql = f"""
    SELECT student, year, array_agg(class) as classes
    FROM {database}.{table}
    group by student, year
    order by student, year
"""
df = athena_client.read_sql_query(sql=sql)

print(df)

# 2_array_agg (distinct):
print()
print("2_array_agg (distinct):")
sql = f"""
    SELECT student, year, array_agg(distinct class) as classes
    FROM {database}.{table}
    group by student, year
    order by student, year
"""
df = athena_client.read_sql_query(sql=sql)

print(df)

# 3_contains
print()
print("3_contains:")
sql = f"""
    with aggregated as (
        SELECT student, year, array_agg(distinct class) as classes
        FROM {database}.{table}
        group by student, year
        order by student, year
    )
    select * from aggregated
    where contains(classes, 'Politics')
"""
df = athena_client.read_sql_query(sql=sql)

print(df)


# 4_array_join:
print()
print("4_array_join:")
sql = f"""
    SELECT student, year, array_join(array_agg(distinct class), ', ') as classes
    FROM {database}.{table}
    group by student, year
    order by student, year
"""
df = athena_client.read_sql_query(sql=sql)

print(df)


# 5_cardinality (length):
print()
print("5_cardinality:")
sql = f"""
    with classes as (
        SELECT student, year, array_agg(class) as classes
        FROM {database}.{table}
        group by student, year
    )
    select * from classes
    where cardinality(classes) = 3
"""
df = athena_client.read_sql_query(sql=sql)

print(df)