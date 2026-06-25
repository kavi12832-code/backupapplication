import psycopg2

conn = psycopg2.connect(
    host="35.170.91.220",
    port="5432",
    database="brainboost",
    user="brainboost",
    password="Brainboost2026"
)

print("Connected")
conn.close()