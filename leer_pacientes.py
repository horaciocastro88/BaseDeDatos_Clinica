
# Primero siempre verificamos si trabajamos o no en entorno virtual
#si no lo vamos a hacer cambiamos en establecer comandos de construccion
#python3 "%f"
#donde dice
#./env/bin/python3 "%f"

import sqlite3

try:
    with sqlite3.connect('BaseDeDatosParcial.db') as conn:
        cursor = conn.cursor()
        
        # Consulta con JOIN (ajustá los nombres de columnas si cambiaste algo)
        query = """
        SELECT 
            p.id_paciente, 
            p.apellido || ', ' || p.nombre AS paciente_completo, 
            os.nombre AS obra_social
        FROM pacientes p
        JOIN obras_sociales os ON p.id_obra_social = os.id_obra_social
        ORDER BY p.id_paciente DESC  -- <--- CAMBIO CLAVE: Ordenar por ID, del más grande al más chico
        LIMIT 10;
        """
        
        print(f"{'ID':<5} | {'PACIENTE':<30} | {'OBRA SOCIAL':<20}")
        print("-" * 60)
        
        cursor.execute(query)
        
        for fila in cursor:
            # fila es una tupla: (id, nombre_completo, obra_social)
            id_p, nombre, os_nombre = fila
            print(f"{id_p:<5} | {nombre:<30} | {os_nombre:<20}")

except sqlite3.Error as e:
    print(f"❌ Error leyendo datos: {e}")
