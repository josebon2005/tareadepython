import mysql.connector

HOST = "localhost"
PORT = 3306
USER = "root"
PASSWORD = "root"
DB = "tarea_python_josebonilla"

def main():
    conn = mysql.connector.connect(
        host=HOST,
        port=PORT,
        user=USER,
        password=PASSWORD,
        database=DB
    )

    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT id, nombre, apellido, email, rol, estado, fecha_registro
        FROM usuarios
        ORDER BY id ASC
    """)

    print("=== LISTADO DE USUARIOS ===")
    for u in cur.fetchall():
        print(f"{u['id']} | {u['nombre']} {u['apellido']} | {u['email']} | {u['rol']} | {u['estado']}")

    cur.close()
    conn.close()

if __name__ == "__main__":
    main()