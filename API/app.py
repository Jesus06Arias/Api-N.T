from flask import Flask, jsonify, request

app = Flask(__name__)

# Datos de ejemplo
items = [{"id": 1, "name": "Laptop"}, {"id": 2, "name": "Mouse"}]

@app.route("/items", methods=["GET"])
def get_items():
    return jsonify(items)

@app.route("/items", methods=["POST"])
def add_item():
    new_item = request.json
    items.append(new_item)
    return jsonify(new_item), 201

if __name__ == "__main__":
    # host=0.0.0.0 permite que el contenedor exponga el servicio
    app.run(host="0.0.0.0", port=8000)

# Construir imagen
docker build -t api-flask .

# Ejecutar contenedor
docker run -p 8000:8000 api-flask

