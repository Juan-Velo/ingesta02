import os, time
import pandas as pd
import mysql.connector
from mysql.connector import Error
import boto3

MYSQL_HOST = os.getenv("MYSQL_HOST", "mysql")
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "pass123")
MYSQL_DB = os.getenv("MYSQL_DB", "demo")
MYSQL_TABLE = os.getenv("MYSQL_TABLE", "empleados")
AWS_BUCKET = os.getenv("AWS_BUCKET", "juan-velo-storage")
CSV_FILE = "empleados_export.csv"

# 🔁 Intentar conexión varias veces
for attempt in range(10):
    try:
        conn = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DB
        )
        print(f"[OK] Conectado a MySQL en intento {attempt + 1}")
        break
    except Error as e:
        print(f"[WARN] MySQL no listo (intento {attempt + 1}): {e}")
        time.sleep(5)
else:
    raise Exception("❌ No se pudo conectar a MySQL después de varios intentos")

df = pd.read_sql(f"SELECT * FROM {MYSQL_TABLE}", conn)
df.to_csv(CSV_FILE, index=False)
print(f"[OK] CSV generado: {CSV_FILE}")

s3 = boto3.client('s3')
s3.upload_file(CSV_FILE, AWS_BUCKET, f"empleados/{CSV_FILE}")
print("[OK] Archivo subido a S3")
