# EcomAssist

**An AI-powered e-commerce customer support assistant built with Flask, LangChain, LangGraph and Groq.**

EcomAssist is an intelligent, multi-agent customer support application designed to simplify e-commerce operations by automating customer queries, order assistance, complaint management, returns and business analytics.

It uses LangGraph to orchestrate specialised AI agents and LangChain tools to interact with PostgreSQL, allowing customer requests to be processed through a structured workflow.

## Project Overview

### The Problem

E-commerce businesses handle large volumes of repetitive customer support requests, including order tracking, delivery enquiries, return eligibility, complaints and product-related questions.

Managing these requests manually can increase response times, create additional operational workload and make it difficult for businesses to extract useful insights from customer and transaction data.

### The Solution

Developed EcomAssist, an AI-powered multi-agent customer support system that combines conversational AI with database-backed tools.

Instead of relying on a single general-purpose chatbot, the application uses a LangGraph-based supervisor workflow to route customer requests to specialised agents and tools based on the task.

The system can retrieve order information, check return eligibility, manage complaints, answer frequently asked questions and generate customer spending and product analytics.

### Business Impact

The application demonstrates how businesses can:

- Reduce repetitive customer support workload through automated query handling.
- Improve customer experience with faster access to order and delivery information.
- Streamline return and complaint-related support processes.
- Make customer and transaction data more accessible through conversational analytics.
- Build a scalable foundation for integrating AI into e-commerce customer support operations.

## Key Features

- **Customer Authentication:** Customer login and session-based authentication using Flask-Login.
- **Order Management:** Order detail retrieval and delivery-status lookup.
- **Return Assistance:** Return eligibility checks and return-related support.
- **Complaint Management:** Complaint creation and complaint-status lookup.
- **FAQ Retrieval:** Semantic FAQ search using Sentence Transformers embeddings.
- **Customer Analytics:** Customer spending, order and product analytics.
- **Conversational Interface:** Natural-language interaction with specialised AI agents and database-backed tools.
- **Analytics Visualisation:** Analytics chart specifications returned to the web frontend.

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| AI Orchestration | LangGraph |
| Agent Framework | LangChain |
| LLM Provider | Groq |
| Language Model | openai/gpt-oss-20b |
| Database | PostgreSQL |
| Database Driver | Psycopg 3 |
| Data Processing | Pandas, NumPy |
| Semantic Search | Sentence Transformers |
| Frontend | HTML, CSS, JavaScript |
| Authentication | Flask-Login |

## Project Architecture

EcomAssist follows a supervisor-based multi-agent architecture.

The supervisor analyses incoming customer requests and routes them to the appropriate specialised workflow. These workflows use LangChain tools to retrieve or process information from the PostgreSQL database.

This separates request classification, task execution and database interaction, making the application easier to maintain and extend.

## Project Structure

```text
EcomAssist/
├── agents/                 # LangChain agent definitions and prompts
├── data/                   # FAQ data and dataset validation utility
├── docs/                   # Database and architecture documentation
├── graph/                  # LangGraph workflow and routing
├── scripts/                # Account administration and manual checks
├── templates/              # Flask HTML templates
├── tools/                  # Database-backed LangChain tools
├── app.py                  # Flask application entry point
├── db.py                   # PostgreSQL connection helper
├── .env.example            # Environment variable template
├── requirements.txt        # Python dependencies
└── README.md
```

## Requirements

- Python 3.11 or newer.
- PostgreSQL.
- Groq API key.
- EcomAssist database tables and required dataset.

Python 3.12 is a sensible starting point, although dependency compatibility should be checked for your environment.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/niharn02/EcomAssist.git
cd EcomAssist
```

### 2. Create a virtual environment

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your own credentials:

- Groq API key.
- PostgreSQL connection details.
- Flask secret key.

Never commit your actual `.env` file.

### 5. Configure the database

The application expects an `ecomassist_v2` PostgreSQL database.

It uses customer, account, order, order-item, product, payment, shipment and return data.

The repository does not currently include a complete database schema or migration script. Database tables must be created and populated separately.

Refer to [Database and Dataset Setup](docs/DATABASE_SETUP.md).

### 6. Run the application

```bash
python app.py
```

Open the local address printed by Flask in your browser.

Debug mode is disabled by default. Enable it only for local development when necessary.

## Utility Scripts

The account-management scripts are intended for controlled development and administrative use.

```bash
python -m scripts.create_test_account
python -m scripts.reset_test_password
```

Manual database checks are available under:

```text
scripts/manual_checks/
```

Run these as Python modules from the project root.

## Dataset

The project uses the following Kaggle dataset:

- **Dataset:** [Indian E-Commerce Sales & Customer Analytics](https://www.kaggle.com/datasets/shiyalkishan01/indian-e-commerce-sales-and-customer-analytics)
- **Publisher:** shiyalkishan01
- **Platform:** Kaggle

The dataset CSV exports are not included in this repository to keep it lightweight.

Download the dataset from the original Kaggle page and place the required CSV files in the `data/` directory, following the database setup documentation.

The dataset's licence and redistribution conditions should be checked before redistributing its contents.

`data/faqs.csv` is retained because the FAQ tool loads it at application startup.

## Environment Variables

| Variable | Purpose |
|---|---|
| `GROQ_API_KEY` | Groq API authentication |
| `DB_HOST` | PostgreSQL host |
| `DB_PORT` | PostgreSQL port |
| `DB_NAME` | Database name |
| `DB_USER` | PostgreSQL username |
| `DB_PASSWORD` | PostgreSQL password |
| `FLASK_SECRET_KEY` | Flask session signing key |
| `COOKIE_SECURE` | Enables secure cookies over HTTPS |

## Security Considerations

- Do not commit API keys, credentials or `.env` files.
- Do not upload customer exports, database backups or production data.
- Use a strong, unique Flask secret key.
- Enable secure cookies when deploying over HTTPS.
- Maintain customer-level authorisation checks for database-backed tools.
- Avoid exposing sensitive information in logs or screenshots.

## Verification Status

The Python source files were syntax-checked during repository preparation.

Full application execution and database-backed workflows require a configured PostgreSQL database, the expected schema and dataset, and a valid Groq API key.

## Future Scope

Potential enhancements include:

- Expanding the specialised agent workflows.
- Adding more advanced customer behaviour and sales analytics.
- Introducing automated support performance monitoring.
- Improving database deployment and migration management.
- Integrating additional LLM providers.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.