import duckdb

con = duckdb.connect("sales.duckdb")

con.execute("""
CREATE TABLE customers AS
SELECT *
FROM read_csv_auto('data/customers.csv');
""")

con.execute("""
CREATE TABLE orders AS
SELECT *
FROM read_csv_auto('data/orders.csv');
""")

print("Data Loaded")
