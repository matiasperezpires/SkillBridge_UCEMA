import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

def inicializar_db():
    conexion = sqlite3.connect('habilidosos.db')
    cursor = conexion.cursor()
    sentenciaSQL = "CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, email TEXT NOT NULL UNIQUE, habilidad TEXT, dinero_en_cuenta REAL, experiencia INTEGER)"
    cursor.execute(sentenciaSQL)
    conexion.commit()
    conexion.close()

def get_db_connection():
    conexion = sqlite3.connect('habilidosos.db')
    conexion.row_factory = sqlite3.Row
    return conexion


@app.route('/api/usuarios', methods=['POST'])
def crear_usuario():
    datos = request.json
    try:
        conexion = get_db_connection()
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO usuarios (nombre, email, habilidad, dinero_en_cuenta, experiencia) 
            VALUES (?, ?, ?, ?, ?)
        """, (
            datos.get('nombre'),
            datos.get('email'),
            datos.get('habilidad'),
            datos.get('dinero_en_cuenta'),
            datos.get('experiencia')
        ))
        conexion.commit()
        conexion.close()
        return jsonify({"mensaje": f"Usuario {datos.get('nombre')} creado"}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": f"El email {datos.get('email')} ya está registrado"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/habilidosos/<string:habilidad_buscada>', methods=['GET'])
def buscar_habilidoso(habilidad_buscada):
    conexion = get_db_connection()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE habilidad = ?", (habilidad_buscada,))
    resultados = cursor.fetchall()
    conexion.close()
    if not resultados:
        return jsonify({"error": "No se encontraron usuarios con esa habilidad"}), 404
    usuarios_encontrados = []
    for fila in resultados:
        usuarios_encontrados.append(dict(fila))
    return jsonify(usuarios_encontrados), 200

if __name__ == '__main__':
    inicializar_db()
    print("Base de datos inicializada.")
    print("Iniciando servidor Flask en http://127.0.0.1:5000")
    app.run(debug=True, port=5000)