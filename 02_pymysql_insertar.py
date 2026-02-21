import pymysql
from datetime import date

HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = "root"
DB = "tarea_python_josebonilla"

def main():
    conn = pymysql.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DB,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )

    try:
        with conn.cursor() as cur:
            sql = """
                INSERT INTO usuarios (nombre, apellido, email, password, telefono, fecha_nacimiento, rol)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            datos = (
                "Luis",
                "Méndez",
                "luis.mendez@example.com",
                "hash_demo_001",
                "55550001",
                date(2001, 6, 10),
                "usuario"
            )

            cur.execute(sql, datos)
            conn.commit()
            print(f"✅ Usuario insertado. ID nuevo: {cur.lastrowid}")

    except pymysql.MySQLError as e:
        conn.rollback()
        print(f"❌ Error MySQL: {e}")

    finally:
        conn.close()

if __name__ == "__main__":
    main()