
from getpass import getpass

from werkzeug.security import generate_password_hash
from db import get_connection


customer_id = input("Existing customer ID: ").strip()
email = input("Test login email: ").strip().lower()
password = getpass("Choose a test password: ")
confirm_password = getpass("Confirm password: ")

if not customer_id or not email or not password:
    raise SystemExit("All fields are required.")

if password != confirm_password:
    raise SystemExit("Passwords do not match.")

if len(password) < 12:
    raise SystemExit("Use a password of at least 12 characters.")

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            "SELECT customer_id FROM customers WHERE customer_id = %s",
            (customer_id,),
        )

        if cur.fetchone() is None:
            raise SystemExit("That customer ID does not exist.")

        cur.execute(
            """
            INSERT INTO customer_accounts (
                customer_id,
                email,
                password_hash
            )
            VALUES (%s, %s, %s)
            RETURNING account_id;
            """,
            (
                customer_id,
                email,
                generate_password_hash(password),
            ),
        )

        account_id = cur.fetchone()[0]

print(f"Test account created successfully. Account ID: {account_id}")
