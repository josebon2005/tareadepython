import mysql.connector
from mysql.connector import Error

HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = "root"
DB = "tarea_python_josebonilla"

conexion = None
cursor = None

try:
    conexion = mysql.connector.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DB
    )

    print("✅ Conectado a MySQL")

    cursor = conexion.cursor()

    cursor.execute("SELECT DATABASE();")
    base = cursor.fetchone()[0]
    print("📌 Base de datos:", base)

    cursor.execute("SELECT COUNT(*) FROM usuarios;")
    total = cursor.fetchone()[0]
    print("👤 Total de usuarios:", total)

except Error as e:
    print("❌ Error:", e)

finally:
    if cursor:
        cursor.close()
    if conexion:
        conexion.close()
    print("🔒 Conexión cerrada")