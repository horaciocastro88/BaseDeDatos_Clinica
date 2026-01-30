
# Primero siempre verificamos si trabajamos o no en entorno virtual
#si no lo vamos a hacer cambiamos en establecer comandos de construccion
#python3 "%f"
#donde dice
#./env/bin/python3 "%f"

import sqlite3
import os

# Nombre de tu base de datos
db_name = 'BaseDeDatosParcial.db' 

# Verificamos que el archivo exista antes de intentar conectar
if not os.path.exists(db_name):
    print(f"❌ ERROR: No encuentro el archivo '{db_name}' en esta carpeta.")
else:
    print(f"✅ Archivo '{db_name}' encontrado.")
    
    try:
        # 1. Conectar a la base de datos
        conn = sqlite3.connect(db_name)
        
        # 2. Crear un cursor (el "puntero" que ejecuta comandos)
        cursor = conn.cursor()
        
        # 3. Ejecutar una consulta interna de SQLite para ver las tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        
        # 4. Obtener resultados
        tablas = cursor.fetchall()
        
        print("\n📂 Tablas encontradas en la base de datos:")
        print("-" * 40)
        for tabla in tablas:
            print(f" - {tabla[0]}") # tabla es una tupla, el nombre es el primer elemento
            
        print("-" * 40)
        print("¡Conexión exitosa!")

    except sqlite3.Error as e:
        print(f"❌ Error de SQLite: {e}")
        
    finally:
        # 5. Siempre cerrar la conexión
        if conn:
            conn.close()
            print("\n🔌 Conexión cerrada.")
