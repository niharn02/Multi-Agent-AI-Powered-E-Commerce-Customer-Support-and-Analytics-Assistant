from unittest.mock import patch

from db import get_connection
from tools.analytics_tools import get_customer_spending_summary


# Get a real customer ID from the database for testing.
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT customer_id
            FROM customer_accounts
            WHERE is_active = TRUE
            LIMIT 1;
        """)
        row = cur.fetchone()

if row is None:
    raise RuntimeError("No active customer account was found.")

test_customer_id = row[0]

# Test the analytics queries without changing Flask authentication.
with patch(
    "tools.analytics_tools.get_authenticated_customer_id",
    return_value=test_customer_id,
):
    result = get_customer_spending_summary()

print("\nAnalytics test result:")
print(result)

assert "total_spending" in result
assert "total_orders" in result
assert "monthly_spending" in result
assert isinstance(result["monthly_spending"], list)

print("\nAnalytics tool test passed.")