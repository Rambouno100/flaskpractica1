from app import app

if __name__ == '__main__':
    app.run(debug=True)

def cargar_datos_iniciales():
    """Inserta contactos de prueba solo si la tabla esta vacia."""
    if Contacto.query.count() > 0:
        return

    contactos = [
        Contacto(nombre='Ana Garcia',     telefono='987654321', email='ana@email.com'),
        Contacto(nombre='Carlos Ramirez', telefono='912345678', email='carlos@email.com'),
        Contacto(nombre='Maria Lopez',    telefono='998877665', email='maria@email.com'),
        Contacto(nombre='Juan Perez',     telefono='955443322', email='juan@email.com'),
        Contacto(nombre='Lucia Torres',   telefono='944556677', email='lucia@email.com'),
    ]
    db.session.add_all(contactos)
    db.session.commit()