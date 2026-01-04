import psycopg2
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import os

load_dotenv()

# Database Connection Details
DB_CONFIG = {
    "host": "localhost",
    "database": "company_db",
    "user": "postgres",
    "password": "1234",
    "port": "5432"
}

def setup_database():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # 1. Enable pgvector extension
    cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")

    # 2. Create Tables
    cur.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100)
        );
        
        CREATE TABLE IF NOT EXISTS employees (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            department_id INT REFERENCES departments(id),
            email VARCHAR(255),
            salary DECIMAL(10,2)
        );

        CREATE TABLE IF NOT EXISTS orders (
            id SERIAL PRIMARY KEY,
            customer_name VARCHAR(100),
            employee_id INT REFERENCES employees(id),
            order_total DECIMAL(10,2),
            order_date DATE
        );

        CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            price DECIMAL(10,2),
            embedding vector(384) 
        );
    """)

    # 3. Populate Sample Data
    cur.execute("INSERT INTO departments (name) VALUES ('Engineering'), ('HR') ON CONFLICT DO NOTHING;")
    cur.execute("INSERT INTO employees (name, department_id, email, salary) VALUES ('Alice', 1, 'alice@co.com', 5000) ON CONFLICT DO NOTHING;")
    cur.execute("INSERT INTO orders (customer_name,employee_id,order_total) VALUES ('M_Ambani',1,50000) ON CONFLICT DO NOTHING;")
    
    # Generate Embeddings for Products
    model = SentenceTransformer('all-MiniLM-L6-v2')
    products = [("Laptop", 1200), ("Mouse", 25), ("Keyboard", 50)]
    
    for name, price in products:
        vec = model.encode(name).tolist()
        cur.execute("INSERT INTO products (name, price, embedding) VALUES (%s, %s, %s)", (name, price, vec))

    conn.commit()
    cur.close()
    conn.close()
    print("Database setup complete.")

if __name__ == "__main__":
    setup_database()