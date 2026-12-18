import duckdb

con = duckdb.connect("sales.duckdb")

print("Tables:")
print(con.execute("SHOW TABLES").fetchall())

print("\nCustomers:")
print(con.execute("SELECT COUNT(*) FROM customers").fetchall())

print("\nOrders:")
print(con.execute("SELECT COUNT(*) FROM orders").fetchall())
