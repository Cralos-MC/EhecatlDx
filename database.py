import sqlite3
from datetime import datetime

DB_NAME = "ehecatldx.db"

def inicializar_db():
    """Crea la base de datos y la tabla si no existen"""
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    
    # Creamos la tabla del historial clínico
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historial_analisis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_paciente TEXT NOT NULL,
            imagen_url TEXT NOT NULL,
            resultado TEXT NOT NULL,
            certeza REAL NOT NULL,
            fecha_registro TEXT NOT NULL
        )
    """)
    
    conexion.commit()
    conexion.close()
    print("¡Base de datos SQLite inicializada correctamente!")

def guardar_analisis(nombre_paciente, imagen_url, resultado, certeza):
    """Inserta un nuevo registro de diagnóstico en la base de datos"""
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute("""
        INSERT INTO historial_analisis (nombre_paciente, imagen_url, resultado, certeza, fecha_registro)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre_paciente, imagen_url, resultado, certeza, fecha_actual))
    
    conexion.commit()
    conexion.close()
    print(f"¡Diagnóstico de {nombre_paciente} guardado en el historial!")

def obtener_historial():
    """Recupera todos los registros de la base de datos, ordenados del más reciente al más viejo"""
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    
    cursor.execute("""
        SELECT id, nombre_paciente, imagen_url, resultado, certeza, fecha_registro 
        FROM historial_analisis 
        ORDER BY id DESC
    """)
    
    registros = cursor.fetchall()
    conexion.close()
    return registros

    