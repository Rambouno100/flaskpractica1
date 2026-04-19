from flask import Flask, render_template

app = Flask(__name__)

productos = [
    {"id": 6,  "nombre": "AT-AT Walker 75440",        "precio": 150, "descripcion": "Icónico vehículo imperial AT-AT en versión LEGO.",         "categoria": "lego-build",   "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-build/at-at-75440.png"},
    {"id": 7,  "nombre": "Imperial Star Destroyer",    "precio": 150, "descripcion": "Imponente destructor estelar imperial en versión LEGO.",   "categoria": "lego-build",   "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-build/imperial-star-destroyer.png"},
    {"id": 8,  "nombre": "Venator Class Cruiser",      "precio": 150, "descripcion": "Crucero de ataque clase Venator en versión LEGO.",         "categoria": "lego-build",   "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-build/venator-class-attack-cruiser.png"},
    {"id": 9,  "nombre": "Captain Rex Helmet",         "precio": 150, "descripcion": "Casco coleccionable del Capitán Rex en versión LEGO.",     "categoria": "lego-helmet",  "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-helmet/captain-rex-helmet.png"},
    {"id": 10, "nombre": "Darth Vader Helmet",         "precio": 150, "descripcion": "Casco coleccionable de Darth Vader en versión LEGO.",      "categoria": "lego-helmet",  "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-helmet/darth-vader-helmet.png"},
    {"id": 11, "nombre": "Jango Fett Helmet",          "precio": 150, "descripcion": "Casco coleccionable de Jango Fett en versión LEGO.",       "categoria": "lego-helmet",  "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-helmet/jango-fett-helmet.png"},
    {"id": 12, "nombre": "Mandalorian Helmet",         "precio": 150, "descripcion": "Casco coleccionable del Mandaloriano en versión LEGO.",    "categoria": "lego-helmet",  "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-helmet/the-mandalorian-helmet.png"},
    {"id": 13, "nombre": "Ahsoka Tano Key Chain",      "precio": 150, "descripcion": "Llavero de Ahsoka Tano en versión LEGO.",                  "categoria": "lego-keyring", "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-keyrings/ahsoka-tano-key-chain.png"},
    {"id": 14, "nombre": "Darth Vader Keyring",        "precio": 150, "descripcion": "Llavero de Darth Vader en versión LEGO.",                  "categoria": "lego-keyring", "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-keyrings/darth-vader-keyring.png"},
    {"id": 15, "nombre": "Grogu Keyring",              "precio": 150, "descripcion": "Llavero de Grogu (Baby Yoda) en versión LEGO.",            "categoria": "lego-keyring", "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-keyrings/grogu-keyring.png"},
    {"id": 16, "nombre": "R2-D2 Key Chain",            "precio": 150, "descripcion": "Llavero del icónico droide R2-D2 en versión LEGO.",        "categoria": "lego-keyring", "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-keyrings/r2-d2-key-chain.png"},
    {"id": 17, "nombre": "Scout Trooper Keyring",      "precio": 150, "descripcion": "Llavero del Scout Trooper imperial en versión LEGO.",      "categoria": "lego-keyring", "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-keyrings/scout-trooper-keyring.png"},
    {"id": 18, "nombre": "Stormtrooper Keyring",       "precio": 150, "descripcion": "Llavero del Stormtrooper imperial en versión LEGO.",       "categoria": "lego-keyring", "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-keyrings/stormtrooper-keyring.png"},
    {"id": 19, "nombre": "Mandalorian Key Light",      "precio": 150, "descripcion": "Llavero con luz del Mandaloriano en versión LEGO.",        "categoria": "lego-keyring", "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/lego-keyrings/the-mandalorian-key-light.jpg"},
    {"id": 20, "nombre": "Captain Rex Graffiti",       "precio": 150, "descripcion": "Póster artístico estilo graffiti del Capitán Rex.",        "categoria": "posters",      "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/posters/Captain%20Rex%20Graffiti.png"},
    {"id": 21, "nombre": "Death Trooper Graffiti",     "precio": 150, "descripcion": "Póster artístico estilo graffiti del Death Trooper.",      "categoria": "posters",      "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/posters/Death%20Trooper%20Graffitti.png"},
    {"id": 22, "nombre": "General Grievous",           "precio": 150, "descripcion": "Póster artístico del General Grievous.",                   "categoria": "posters",      "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/posters/General%20Grevious.png"},
    {"id": 23, "nombre": "The Mandalorian",            "precio": 150, "descripcion": "Póster artístico del Mandaloriano.",                       "categoria": "posters",      "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/posters/Mandalorian.png"},
    {"id": 24, "nombre": "Battle of Hoth",             "precio": 150, "descripcion": "Póster artístico de la Batalla de Hoth.",                  "categoria": "posters",      "imagen": "https://pub-61073583d5d64ebc8e9eb16eff49396a.r2.dev/posters/battle%20of%20hoth.png"},
]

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

if __name__ == "__main__":
    app.run(debug=True)