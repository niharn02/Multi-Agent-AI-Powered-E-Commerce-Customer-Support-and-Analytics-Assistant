# Multi-Agent AI-Powered E-Commerce Customer Support and Analytics Assistant

**An AI-powered e-commerce customer support and analytics application built with Python, Flask, LangChain, LangGraph, Groq and PostgreSQL.**

The Multi-Agent AI-Powered E-Commerce Customer Support and Analytics Assistant is an intelligent customer support application that brings common e-commerce operations into a conversational interface. Customers can retrieve order information, check delivery details, request returns, register complaints, find answers to frequently asked questions and explore their spending and purchase patterns.

The application combines LLM-powered agents, deterministic Python workflows and database-backed tools to process customer requests through a structured LangGraph architecture.

---

## Project Overview

### The Problem

E-commerce businesses handle a large volume of repetitive customer support requests, including order tracking, delivery enquiries, return eligibility, complaints and product-related questions.

Customers often need to navigate multiple pages or contact customer support to complete these tasks. For businesses, handling these requests manually increases operational workload, can delay responses and makes it harder to extract useful insights from customer and transaction data.

### The Objective

Develop an AI-powered customer support application that automates common e-commerce support workflows and provides customers with conversational access to their order and purchase information.

### The Solution

Developed the Multi-Agent AI-Powered E-Commerce Customer Support and Analytics Assistant, a conversational AI application that integrates Flask, LangChain, LangGraph, Groq and PostgreSQL.

Rather than relying on a single general-purpose chatbot, the application uses a supervisor-based LangGraph workflow to classify customer requests and route them to specialised workflows.

It combines:

- LLM-powered agents for FAQ and complaint-related interactions.
- Deterministic Python workflows for structured order and return operations.
- Database-backed LangChain tools for retrieving and processing customer information.
- Semantic search for retrieving relevant FAQ answers.
- Analytics tools for analysing customer spending, orders and purchased products.

### Business Impact

The application demonstrates how AI can help e-commerce businesses:

- Reduce repetitive customer support workload through automated query handling.
- Improve customer experience by providing conversational access to order and delivery information.
- Streamline return and complaint-related support processes.
- Make customer purchase and spending information easier to access.
- Support data-driven decisions through customer and order analytics.
- Establish a foundation for integrating AI into existing e-commerce operations.

---

## Key Features

### 1. Customer Authentication

- Customer login using email and password.
- Password hash verification.
- Session management using Flask-Login.
- Protected chatbot and customer-specific operations.
- Active account validation.

### 2. Order Management

- Retrieve individual order details.
- Check order and delivery information.
- View customer order history.
- Retrieve products associated with an order.
- Support order-related follow-up questions.

### 3. Return and Refund Management

- Check return eligibility for individual products.
- Retrieve orders containing return-eligible products.
- Select an order and a specific product for return.
- Collect the customer's reason for returning a product.
- Recheck eligibility before creating a return.
- Create return requests and provide confirmation details.
- Retrieve existing return status information.

### 4. Complaint Management

- Validate an order before accepting a complaint.
- Check complaint eligibility.
- Identify existing active complaints to prevent duplicate registrations.
- Collect complaint descriptions through a conversational workflow.
- Register complaints.
- Retrieve complaint status using a complaint ID or order ID.

### 5. FAQ Assistance

- Answer frequently asked questions.
- Retrieve relevant FAQ information using semantic search.
- Generate embeddings using Sentence Transformers.
- Use FAQ data stored in `data/faqs.csv`.

### 6. Customer Analytics

- Analyse customer spending patterns.
- Retrieve category-wise spending.
- Analyse spending trends over time.
- Retrieve top-purchased products.
- Explore order history and order statistics.
- Analyse orders over specified date ranges.
- Generate chart specifications based on analytics results.
- Return chart data for frontend visualisation.

### 7. Multi-Agent AI Architecture

- Supervisor-based request classification and routing.
- Six specialised LangGraph workflow nodes.
- LLM-powered FAQ and Complaint agents.
- Deterministic Python workflows for order and return operations.
- Database-backed tools for retrieving and processing customer information.
- Conversational context for multi-step interactions.

---

## Application Workflow

The application follows a supervisor-based architecture that combines Flask-managed workflows, LangGraph routing, specialised workflow nodes and PostgreSQL database operations.

### Step 1 – Customer Authentication

Customers access the application through the login page.

Flask-Login validates their account against the `customer_accounts` table, verifies the password hash and checks whether the account is active.

After successful authentication, a customer session is established and the chatbot becomes accessible.

### Step 2 – Customer Query Processing

The customer submits a message through the chatbot interface.

Flask processes the request, extracts relevant identifiers such as order IDs and complaint IDs, and maintains conversation state using the session.

### Step 3 – Direct Flask Workflows

Some operations are handled directly by Flask before invoking LangGraph.

**Return requests**
- Order selection.
- Product selection.
- Reason collection.
- Return eligibility rechecking.
- Return request creation.

**Complaint registration**
- Order validation.
- Complaint eligibility checks.
- Duplicate complaint checks.
- Complaint description collection.
- Complaint registration.

### Step 4 – LangGraph Workflow

Requests that are not completed through the direct Flask workflows are passed to the compiled LangGraph workflow.

The graph starts with the Supervisor Node, which classifies the request and routes it to one of six destination nodes.

### Step 5 – Specialised Workflow Nodes

The compiled LangGraph workflow contains six nodes:

| Node | Responsibility |
|---|---|
| Order Node | Retrieves order details and associated return information using database tools. |
| My Orders Node | Retrieves and summarises the authenticated customer's order history. |
| FAQ Node | Uses the FAQ agent to retrieve relevant answers through semantic search. |
| Complaint Node | Uses the Complaint agent to handle complaint-related requests and follow-ups. |
| Return/Refund Node | Handles return and refund status enquiries and return-related operations. |
| Analytics Node | Executes analytics tools to retrieve customer spending, order and product information. |

### Step 6 – Database and Tool Execution

The relevant workflow uses its database-backed tools to retrieve or process information from PostgreSQL.

The database contains information relating to:

- Customer accounts.
- Customers.
- Orders.
- Order items.
- Products.
- Payments.
- Shipments.
- Returns.
- Complaints.

The FAQ functionality also uses `data/faqs.csv` and Sentence Transformer embeddings for semantic retrieval.

### Step 7 – Response Generation

The graph returns the result to Flask.

Flask formats the response and returns it to the frontend.

For analytics requests, it additionally generates a chart specification and extracts the corresponding chart rows.

### Step 8 – Frontend Visualisation

The chatbot displays the conversational answer.

When suitable analytics chart information is available, the frontend uses Chart.js to render the visualisation.

---

## Understanding the Multi-Agent Architecture

The application combines LLM-powered agents with deterministic workflow nodes. Not every graph node is an independent AI agent.

### Supervisor Node

The Supervisor Node uses a Groq-hosted language model with structured output and routing rules to classify customer requests.

It identifies one of six supported intents:

| Intent | Destination |
|---|---|
| `order` | Order Node |
| `my_orders` | My Orders Node |
| `faq` | FAQ Node |
| `return_refund` | Return/Refund Node |
| `complaint` | Complaint Node |
| `analytics` | Analytics Node |

The supervisor uses explicit intent information when provided by Flask, deterministic phrase and ordinal rules where applicable, and model-based classification for other requests.

### LLM-Powered Agents

The application defines three agents in `agents/order_agents.py`:

**1. Order Support Agent**
- Defined with order-related tools.
- Not currently connected to the compiled LangGraph workflow.

**2. FAQ Agent**
- Used by the FAQ Node.
- Retrieves relevant answers through FAQ semantic search.

**3. Complaint Agent**
- Used by the Complaint Node.
- Processes complaint-related requests and follow-ups.

### Deterministic Workflow Nodes

The compiled graph also contains Python workflow nodes that execute application logic and database tools directly.

These include:

- Order Node.
- My Orders Node.
- Return/Refund Node.

The Analytics Node uses a custom tool-calling workflow to select and execute relevant analytics tools.

**Architecture clarification:** Although an Order Support Agent is defined in the project, the compiled graph currently uses a dedicated `order_node()` function rather than invoking that agent. The active Order Node executes Python logic and calls database tools directly.

Similarly, some return and complaint registration steps are handled directly in Flask before LangGraph is invoked.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Authentication | Flask-Login |
| Agent Framework | LangChain |
| Workflow Orchestration | LangGraph |
| Language Model Provider | Groq |
| Configured Language Model | `openai/gpt-oss-20b` |
| Database | PostgreSQL |
| Database Driver | Psycopg 3 |
| Environment Configuration | python-dotenv |
| Data Processing | Pandas, NumPy |
| FAQ Semantic Search | Sentence Transformers |
| Frontend | HTML, CSS, JavaScript |
| Chart Visualisation | Chart.js |

---

## Project Structure

```text
EcomAssist/
│
├── agents/
│   ├── __init__.py
│   └── order_agents.py
│
├── data/
│   ├── faqs.csv
│   └── validate_dataset.py
│
├── docs/
│   ├── DATABASE_SETUP.md
│   ├── design.md
│   └── ux-contract.md
│
├── graph/
│   ├── __init__.py
│   └── graph.py
│
├── scripts/
│   ├── __init__.py
│   ├── create_test_account.py
│   ├── reset_test_password.py
│   │
│   └── manual_checks/
│       ├── __init__.py
│       ├── check_analytics.py
│       └── check_database_tables.py
│
├── templates/
│   ├── design.md
│   ├── ecom_index.html
│   ├── login.html
│   └── ux-contract.md
│
├── tools/
│   ├── __init__.py
│   ├── analytics_tools.py
│   └── order_tools.py
│
├── app.py
├── db.py
├── .env.example
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

---

## Requirements

Before running the application, make sure you have:

- Python 3.11 or newer.
- PostgreSQL installed and running.
- A Groq API key.
- The required PostgreSQL database and tables.
- The dataset files required by the application.

Python 3.12 is a sensible starting point. Other Python versions may require dependency compatibility checks.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/niharn02/EcomAssist.git

cd EcomAssist
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

Upgrade pip and install the required packages:

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file using the example configuration.

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Open `.env` and provide your own credentials.

| Variable | Purpose |
|---|---|
| `GROQ_API_KEY` | API key for the Groq-hosted language model |
| `DB_HOST` | PostgreSQL host |
| `DB_PORT` | PostgreSQL port |
| `DB_NAME` | PostgreSQL database name |
| `DB_USER` | PostgreSQL username |
| `DB_PASSWORD` | PostgreSQL password |
| `FLASK_SECRET_KEY` | Flask session signing key |
| `COOKIE_SECURE` | Enables secure cookies when deployed over HTTPS |
| `FLASK_DEBUG` | Controls Flask debug mode during local development |

Example configuration:

```env
GROQ_API_KEY=your_groq_api_key

DB_HOST=localhost
DB_PORT=5432
DB_NAME=ecomassist_v2
DB_USER=postgres
DB_PASSWORD=your_database_password

FLASK_SECRET_KEY=your_long_random_secret
COOKIE_SECURE=false
FLASK_DEBUG=false
```

Never upload your actual `.env` file or expose API keys and database credentials.

### 5. Configure PostgreSQL

The application uses a PostgreSQL database named:

```text
ecomassist_v2
```

The application expects tables for:

- `customer_accounts`
- `customers`
- `orders`
- `order_items`
- `products`
- `payments`
- `shipments`
- `returns`
- `complaints`

The database must be configured and populated before the application can fully operate.

Refer to [Database Setup](docs/DATABASE_SETUP.md) for further information.

**Important:** The repository does not currently contain a complete SQL schema or migration script. You must obtain the original database schema or create a reviewed schema based on the SQL queries used by the application and tools.

### 6. Prepare the Dataset

The FAQ functionality reads:

```text
data/faqs.csv
```

The larger e-commerce dataset CSV exports are intentionally excluded from the repository.

The project uses the following Kaggle dataset:

- **Dataset:** [Indian E-Commerce Sales & Customer Analytics](https://www.kaggle.com/datasets/shiyalkishan01/indian-e-commerce-sales-and-customer-analytics)
- **Publisher:** shiyalkishan01
- **Platform:** Kaggle

Download the required dataset files from their original source, verify the applicable licence and attribution requirements, and place the files in the local `data/` directory before importing them into PostgreSQL.

The repository includes a dataset validation utility:

```bash
python data/validate_dataset.py
```

Run this utility after placing the required dataset files in `data/`.

**Dataset note:** `data/faqs.csv` is retained because the FAQ tool loads it at application startup. The larger dataset CSV exports are not included to keep the repository lightweight. Check the dataset's licence and redistribution conditions before redistributing its contents.

### 7. Run the Application

From the project root, execute:

```bash
python app.py
```

Open the local address printed by Flask in your browser.

Flask debug mode is disabled by default. Enable it only for local development and never in production.

---

## Utility and Testing Scripts

The project includes additional scripts for development and database checks.

### Account Management

Create a test customer account:

```bash
python -m scripts.create_test_account
```

Reset a test customer's password:

```bash
python -m scripts.reset_test_password
```

These scripts require a configured PostgreSQL database and should only be used for controlled development or administrative purposes.

### Manual Database and Analytics Checks

Check the database tables:

```bash
python -m scripts.manual_checks.check_database_tables
```

Run analytics checks:

```bash
python -m scripts.manual_checks.check_analytics
```

Run these scripts from the project root with the required database configuration.

---

## Security Considerations

- Never commit `.env` files, API keys or database credentials.
- Use a strong and unique Flask secret key.
- Keep Flask debug mode disabled in production.
- Enable secure session cookies when deploying over HTTPS.
- Do not upload real customer records, private database exports or backups.
- Maintain customer authorisation checks for customer-specific operations.
- Use appropriately licensed datasets and follow their redistribution conditions.
- Avoid exposing sensitive information in logs or screenshots.

---

## Current Verification Status

The Python source files were syntax-checked during repository preparation. This does not establish that the complete application starts successfully or that every database-backed workflow works correctly.

Full application verification requires:

- A configured PostgreSQL database.
- The expected database schema and records.
- Correct environment variables.
- Installed Python dependencies.
- A valid Groq API key.
- Testing of login, order support, returns, complaints, FAQ retrieval and analytics workflows.

The project should be tested in a fresh local environment before being considered production-ready.

---

## Future Enhancements

Potential areas for further development include:

- Connecting the defined Order Support Agent to the compiled LangGraph workflow.
- Expanding specialised agent capabilities.
- Improving conversational context and memory.
- Adding further customer support workflows.
- Enhancing analytics and reporting.
- Exploring Model Context Protocol (MCP) integration.
- Improving database deployment and migration management.
- Integrating additional LLM providers.

---

## License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for the complete licence terms.

The MIT License applies to the project's original code. Third-party libraries, language models and external datasets remain subject to their respective licences and terms.
