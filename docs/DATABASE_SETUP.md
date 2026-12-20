# Database and dataset setup

## Database expected by the application

Configure PostgreSQL connection values in `.env`. The default database name in `db.py` is `ecomassist_v2`. The application and tools reference these tables:

- `customers`
- `customer_accounts`
- `orders`
- `order_items`
- `products`
- `payments`
- `shipments`
- `returns`

The current source archive did not contain a complete SQL schema or migration set. This document therefore does not invent column definitions or constraints. Use the original database schema/DDL from the development environment, or create a reviewed migration set based on the actual SQL queries in `app.py` and `tools/`.

## Dataset files

The FAQ feature reads `data/faqs.csv` when `tools/order_tools.py` is imported. The original dataset archive also contained these larger CSV exports, which are intentionally not committed in this repository copy:

- `customers.csv`
- `orders.csv`
- `order_items.csv`
- `products.csv`
- `payments.csv`
- `shipments.csv`
- `returns.csv`

Download them from the original public publisher, verify the dataset licence and attribution requirements, and place them in `data/` before importing the records into PostgreSQL. The original source URL and licence were not present in the supplied project files, so they must be confirmed before redistribution.

The existing `data/validate_dataset.py` script checks row counts, duplicate IDs and selected foreign-key relationships. Run it only after placing the required CSV files in `data/`:

```bash
python data/validate_dataset.py
```

## Important

Do not use real customer data or production database exports in a public repository. Use appropriately licensed public or synthetic data and follow its redistribution conditions.
