# 🛡️ Groq-Powered Secure AI Database Assistant

A high-performance, **RAG-capable** application that allows users to query a **PostgreSQL** database using natural language. This project features a **Dual-LLM Security Architecture** to provide a safe interface for data interaction, combining semantic vector search with traditional SQL execution.

---

## 🚀 Key Features

* **Natural Language to SQL:** Transform plain English into complex PostgreSQL queries using **Llama 3.1** on **Groq**.
* **Semantic Vector Search:** Find records based on *meaning* rather than keywords using `pgvector` and `sentence-transformers`.
* **Dual-LLM Guardrails:**
    * **The Bouncer:** A dedicated LLM that audits prompts for malicious intent before processing.
    * **The Generator:** A specialized LLM restricted to generating read-only `SELECT` statements.
* **Hybrid Intelligence:** Automatically handles factual data queries via SQL and conceptual discovery via Vector search.
* **Streamlit Interface:** A clean, responsive dashboard for real-time data exploration.

---

## 🛡️ Security Architecture

This project implements a **Defense-in-Depth** strategy to ensure database integrity:

* **Intent Audit:** The **"Bouncer" LLM** analyzes input for SQL Injection or Prompt Injection attempts.
* **Read-Only Constraints:** The System Prompt explicitly restricts the AI to `SELECT` operations only.
* **Python Kill-Switch:** A hard-coded logic layer checks for forbidden keywords (e.g., `DROP`, `DELETE`, `TRUNCATE`) before the query hits the DB.
* **Parameterized Execution:** Uses safe placeholders via `psycopg2` to prevent classic string-based injection.

---

## 🛠️ Tech Stack

* **Frontend:** [Streamlit](https://streamlit.io/)
* **LLM Inference:** [Groq Cloud](https://groq.com/) (Llama 3.1)
* **Database:** [PostgreSQL](https://www.postgresql.org/) + [pgvector](https://github.com/pgvector/pgvector)
* **Embeddings:** `all-MiniLM-L6-v2` (Sentence-Transformers)
* **Python Libraries:** `psycopg2-binary`, `python-dotenv`, `sentence-transformers`, `groq`

---

## 📥 Installation & Setup

### 1. Prerequisites
* **PostgreSQL** installed with the `pgvector` extension.
* A **Groq API Key**.

### 2. Clone & Install
```bash
git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Database Setup

To enable vector search and prepare the schema, run the following commands in your **PostgreSQL** terminal:

```sql
-- Create the database
CREATE DATABASE company_db;

-- Connect to company_db and enable pgvector
CREATE EXTENSION IF NOT EXISTS vector;

-- Create Tables
CREATE TABLE departments (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    department_id INTEGER REFERENCES departments(id),
    email TEXT UNIQUE,
    salary NUMERIC
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    price NUMERIC,
    embedding vector(384) -- Dimension for all-MiniLM-L6-v2
);
```

### 4. Environment Configuration

Create a `.env` file in the root directory. This file will store your sensitive credentials. **Never commit this file to GitHub.**

```env
GROQ_API_KEY=your_actual_groq_api_key_here
DB_HOST=localhost
DB_NAME=company_db
DB_USER=postgres
DB_PASS=1234
DB_PORT=5432
```
## 🖥️ Usage

1. **Start the Application:**
   Run the following command in your terminal:
   ```bash
   streamlit run app.py

## 📂 Project Structure
```
├── app.py              # Main Streamlit application & AI logic
├── .env                # Secret API keys and DB credentials (local only)
├── .gitignore          # Tells Git to ignore sensitive files like .env
├── requirements.txt    # List of required Python packages
└── README.md           # Project documentation and setup guide
```