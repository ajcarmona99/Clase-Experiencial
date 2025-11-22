import oracledb

def get_conn():
    return oracledb.connect(
        user="SYSTEM",
        password="1234",
        dsn="localhost:1521/XEPDB1"
    )

def init_oracle():
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM estudiantes_experiencial")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO estudiantes_experiencial(id_estudiante, nombre) VALUES (1,'Carlos Gómez')")
        cur.execute("INSERT INTO estudiantes_experiencial(id_estudiante, nombre) VALUES (2,'María López')")
        cur.execute("INSERT INTO estudiantes_experiencial(id_estudiante, nombre) VALUES (3,'Ana Torres')")

    cur.execute("SELECT COUNT(*) FROM tutores_experiencial")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO tutores_experiencial VALUES (1,'Profesor Alberto')")
        cur.execute("INSERT INTO tutores_experiencial VALUES (2, 'Tutora Elena')")

    con.commit()
    con.close()

def obtener_estudiantes():
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT id_estudiante, nombre FROM estudiantes_experiencial ORDER BY id_estudiante")
    data = cur.fetchall()
    con.close()
    return data

def obtener_tutores():
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT id_tutor, nombre FROM tutores_experiencial ORDER BY id_tutor")
    data = cur.fetchall()
    con.close()
    return data

def listar_estancias():
    con = get_conn()
    cur = con.cursor()
    cur.execute("""
        SELECT e.id_estancia,
        nombre AS estudiante,
        nombre AS tutor,
        e.fecha_inicio,
        e.fecha_fin
        FROM estancias_experiencial e
        JOIN estudiantes_experiencial s ON s.id_estudiante = e.id_estudiante
        JOIN tutores_experiencial t ON t.id_tutor = e.id_tutor
    """)
    data = cur.fetchall()
    con.close()
    return data

def crear_estancia(id_estudiante, id_tutor, fecha_inicio, fecha_fin):
    con = get_conn()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO estancias_experiencial(id_estudiante, id_tutor, fecha_inicio, fecha_fin)
        VALUES (?, ?, ?, ?)
    """, (id_estudiante, id_tutor, fecha_inicio, fecha_fin))
    print(f"Id_e: {id_estudiante} ,Id_t:{id_tutor}, fecha_inicio: {fecha_inicio}, fecha_fin:{fecha_fin}")
    con.commit()
    con.close()


init_oracle()

crear_estancia(1, 1, '2025-05-01', '2026-06-01')