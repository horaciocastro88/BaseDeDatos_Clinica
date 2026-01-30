
# Primero siempre verificamos si trabajamos o no en entorno virtual
#si no lo vamos a hacer cambiamos en establecer comandos de construccion
#python3 "%f"
#donde dice
#./env/bin/python3 "%f"

import sqlite3

def agregar_paciente(nombre, apellido, id_obra_social):
    try:
        with sqlite3.connect('BaseDeDatosParcial.db') as conn:
            cursor = conn.cursor()
            
            # La Query con marcadores de posición (?)
            sql = """
            INSERT INTO pacientes (nombre, apellido, id_obra_social)
            VALUES (?, ?, ?);
            """
            
            # Los datos van en una tupla aparte
            datos = (nombre, apellido, id_obra_social)
            
            cursor.execute(sql, datos)
            
            # ¡IMPORTANTE! En SQLite los cambios no se guardan si no hacés commit
            conn.commit()
            
            print(f"✅ Paciente {apellido}, {nombre} insertado con éxito.")
            print(f"🆔 ID generado: {cursor.lastrowid}") # Te dice qué ID autoincremental le tocó

    except sqlite3.Error as e:
        print(f"❌ Error al insertar: {e}")

# --- Probamos la función ---
if __name__ == "__main__":
    print("🏥 Alta de Paciente de Prueba")
    
    # Asumimos que la obra social con ID 1 existe (creada en tu script SQL)
    # Podés cambiar los datos aquí
    agregar_paciente("Bruno", "Alvarez", 2)
