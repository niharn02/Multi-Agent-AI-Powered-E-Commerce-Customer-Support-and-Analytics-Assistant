
from getpass import getpass
from werkzeug.security import generate_password_hash
from db import get_connection

email = input("Test account email: ").strip().lower()
password = getpass("New password (minimum 12 characters): ")
confirm_password = getpass("Confirm new password: ")

if len(password) < 12:
    raise SystemExit("Password must be at least 12 characters.")

if password != confirm_password:
    raise SystemExit("Passwords do not match.")

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            """
            UPDATE customer_accounts
            SET password_hash = %s
            WHERE LOWER(email) = LOWER(%s)
            RETURNING account_id, email;
            """,
            (generate_password_hash(password), email),
        )

        account = cur.fetchone()

if account is None:
    raise SystemExit("No account found with that email.")

print(f"Password reset successfully for {account[1]}.")