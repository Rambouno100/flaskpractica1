from app import app, db

@app.route('/')
def index():
    return render_template('index.html', productos=productos)

@app.route('/categoria/<categoria>')
def categoria(categoria):
    filtrados = [p for p in productos if p["categoria"] == categoria]
    return render_template("categoria.html", productos=filtrados, categoria=categoria)

@app.route('/producto/<int:product_id>')
def producto(product_id):
    encontrado = next((p for p in productos if p["id"] == product_id), None)
    return render_template("detalle.html", producto=encontrado)

@app.route("/acerca")
def acerca():
    return render_template("acerca.html")
