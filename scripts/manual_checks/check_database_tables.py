
from db import get_connection

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT
                (SELECT COUNT(*) FROM customers),
                (SELECT COUNT(*) FROM products),
                (SELECT COUNT(*) FROM orders),
                (SELECT COUNT(*) FROM order_items),
                (SELECT COUNT(*) FROM shipments),
                (SELECT COUNT(*) FROM returns);
        """)

        counts = cur.fetchone()

        table_names = [
            "customers",
            "products",
            "orders",
            "order_items",
            "shipments",
            "returns",
        ]

        

        for table_name, count in zip(table_names, counts):
            print(f"{table_name}: {count:,}")





