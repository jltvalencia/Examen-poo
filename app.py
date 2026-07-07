from flask import Flask, request, jsonify
import psycopg2

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="inventario",
        user="postgres",
        password="12345"
    )
# Listar todos los productos
@app.route("/productos", methods=["GET"])
def listar_productos():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nombre, precio, activo, fecha_ingreso
        FROM inventario
        ORDER BY id
    """)

    productos = cursor.fetchall()

    cursor.close()
    conn.close()

    resultado = []
    for p in productos:
        resultado.append({
            "id": p[0],
            "nombre": p[1],
            "precio": float(p[2]),
            "activo": p[3],
            "fecha_ingreso": p[4]
        })

    return jsonify(resultado)

# Obtener un producto por ID
@app.route("/productos/<int:id>", methods=["GET"])
def obtener_producto(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nombre, precio, activo, fecha_ingreso
        FROM inventario
        WHERE id=%s
    """, (id,))

    producto = cursor.fetchone()

    cursor.close()
    conn.close()

    if producto is None:
        return jsonify({"mensaje": "Producto no encontrado"}), 404

    return jsonify({
        "id": producto[0],
        "nombre": producto[1],
        "precio": float(producto[2]),
        "activo": producto[3],
        "fecha_ingreso": producto[4]
    })

# Crear producto
@app.route("/productos", methods=["POST"])
def crear_producto():
    datos = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO inventario(nombre, precio, activo)
        VALUES(%s, %s, %s)
    """, (
        datos["nombre"],
        datos["precio"],
        datos["activo"]
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"mensaje": "Producto creado correctamente"}), 201

# Actualizar producto
@app.route("/productos/<int:id>", methods=["PUT"])
def actualizar_producto(id):
    datos = request.get_json()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE inventario
        SET nombre=%s,
            precio=%s,
            activo=%s
        WHERE id=%s
    """, (
        datos["nombre"],
        datos["precio"],
        datos["activo"],
        id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"mensaje": "Su producto fue actualizado correctamente"})

# Eliminar producto
@app.route("/productos/<int:id>", methods=["DELETE"])
def eliminar_producto(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM inventario WHERE id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"mensaje": "Producto eliminado correctamente"})

if __name__ == "__main__":
    app.run(debug=True)