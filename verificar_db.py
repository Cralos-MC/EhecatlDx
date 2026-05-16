import sqlite3

DB_NAME = "ehecatldx.db"
print(f"--- Abriendo base de datos: {DB_NAME} ---")

try:
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()
    
    cursor.execute("SELECT * FROM historial_analisis")
    registros = cursor.fetchall()
    
    if not registros:
        print("\n[INFO] La base de datos está vacía. ¡Haz un análisis en la web primero!")
    else:
        print(f"\n¡Éxito! Se encontraron {len(registros)} diagnósticos guardados:\n")
        
        # 1. Obtenemos los nombres reales de las columnas en la BD
        nombres_columnas = [desc[0].upper() for desc in cursor.description]
        print(" | ".join(nombres_columnas))
        print("-" * 80)
        
        # 2. Imprimimos cada fila a prueba de errores (convirtiendo todo a texto seguro)
        for fila in registros:
            fila_texto = [str(dato) for dato in fila]
            print(" | ".join(fila_texto))

except Exception as e:
    print(f"\n[ERROR]: {e}")
finally:
    conexion.close()
    print("\n--- Conexión cerrada ---")