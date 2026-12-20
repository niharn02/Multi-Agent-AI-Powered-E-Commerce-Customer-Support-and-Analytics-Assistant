# Repository cleanup notes

This copy was prepared from the supplied EcomAssist 2.0 archive. The original archive is unchanged.

- Excluded the real `.env` file; use `.env.example` to create a local copy.
- Expanded `.gitignore` to cover secrets, Python caches, virtual environments, build output, logs and local dataset exports.
- Removed Python cache files and old graph/template backups from this publishable copy.
- Removed temporary diagnostic scripts from the project root.
- Moved account-management scripts into `scripts/` and manual database checks into `scripts/manual_checks/`.
- Excluded the large dataset CSVs except `data/faqs.csv`, pending confirmation of the source URL and redistribution licence.
- Removed an unconditional `traceback.print_exc()` call that ran at graph-module import time without an active exception.
- Added project setup documentation and a dependency manifest.

This cleanup does not claim full runtime validation. Database schema, dataset provenance/licensing and live Groq integration still need confirmation.
