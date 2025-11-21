import psycopg2
import pandas as pd

# === CONFIGURE THIS ===
DB_NAME = "NCBI_ETL"
DB_USER = "postgres"
DB_PASS = "12th_Std"
DB_HOST = "localhost"
DB_PORT = "5432"

df = pd.read_csv("data/genes_clean.csv")

try:
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        host=DB_HOST,
        port=DB_PORT
    )

    cur = conn.cursor()

    # Create table if not exists
    cur.execute("""
        CREATE TABLE IF NOT EXISTS genes(
            gene_id INT PRIMARY KEY,
            symbol VARCHAR(50),
            chromosome VARCHAR(10),
            start BIGINT,
            end_pos BIGINT,
            summary TEXT,
            gene_length BIGINT
        );
    """)

    # Insert rows
    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO genes (
                gene_id, symbol, chromosome, start, end_pos, summary, gene_length
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (gene_id) DO NOTHING;
        """, tuple(row))

    conn.commit()
    print("=== Loaded into PostgreSQL Successfully ===")

except Exception as error:
    print("❌ ERROR:", error)

finally:
    if 'conn' in locals():
        conn.close()
