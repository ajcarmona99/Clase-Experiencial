import sqlite3
import pandas as pd

DB_NAME = "residencia.db"

def get_conn():
    return sqlite3.connect(DB_NAME) ## Se conecta a la base de datos si la hay y si no la crea

def init_db():
    con = get_conn() # Si no hay una base de datos de datos me la creas
    cur = con.cursor()

    # CREAR TABLAS

    cur.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id_estudiante INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS tutores (
            id_tutor INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS estancias (
            id_estancia INTEGER PRIMARY KEY AUTOINCREMENT,
            id_estudiante INTEGER,
            id_tutor INTEGER,
            fecha_inicio TEXT,
            fecha_fin TEXT,
            FOREIGN KEY (id_estudiante) REFERENCES estudiantes(id_estudiante),
            FOREIGN KEY (id_tutor) REFERENCES tutores(id_tutor)
        );
    """)

    # INSERTAR ESTUDIANTES

    cur.execute("SELECT COUNT(*) FROM estudiantes")

    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO estudiantes (nombre) VALUES (?)",
            [
                ("Carlos Gómez", ),
                ("María López", ),
                ("Ana Torres", ),
                ("Luis Martínez", )
            ]
        )

    cur.execute("SELECT COUNT(*) FROM tutores")

    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO tutores (nombre) VALUES (?)",
            [
                ("Profesor Alberto",),
                ("Tutora Elena",),
                ("Tutor Javier",)
            ]
        )

    cur.execute("SELECT COUNT(*) FROM estancias")

    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO estancias (id_estudiante, id_tutor, fecha_inicio, fecha_fin) VALUES (?, ?, ?, ?)",
            [
                (1, 1, "2024-01-10", "2024-02-20"),
                (2, 2, "2024-03-01", "2024-03-30"),
                (3, 3, "2024-04-15", "2024-05-15")
            ]
        )

    con.commit()
    con.close()

def run_query(query):
    con = get_conn()
    df = pd.read_sql_query(query, con)
    con.close()
    return df

def get_tables():
    con = get_conn()
    cur = con.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [x[0] for x in cur.fetchall()]
    con.close()
    return tables

init_db()