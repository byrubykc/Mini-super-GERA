import sqlite3
import hashlib

def conectar():
    conexion = sqlite3.connect("minisuper.db")
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion

def cifrar(contrasena):
    return hashlib.sha256(contrasena.encode()).hexdigest()

def crear_tablas():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS usuario (
        id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT,
        direccion TEXT,
        nombre_usuario TEXT UNIQUE NOT NULL,
        contrasena TEXT NOT NULL,
        rol TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS cliente (
        id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        contacto TEXT
    );
    CREATE TABLE IF NOT EXISTS cuenta_credito (
        id_cuenta INTEGER PRIMARY KEY AUTOINCREMENT,
        limite_credito REAL NOT NULL,
        saldo REAL NOT NULL DEFAULT 0,
        fecha_alta TEXT NOT NULL,
        fecha_ultimo_pago TEXT,
        id_cliente INTEGER NOT NULL UNIQUE,
        FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente)
    );
    CREATE TABLE IF NOT EXISTS producto (
        id_producto INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo_barras TEXT UNIQUE NOT NULL,
        nombre TEXT NOT NULL,
        costo REAL NOT NULL,
        precio REAL NOT NULL,
        descripcion TEXT,
        stock INTEGER NOT NULL DEFAULT 0,
        categoria TEXT,
        fecha_caducidad TEXT
    );
    CREATE TABLE IF NOT EXISTS venta (
        id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT NOT NULL,
        subtotal REAL NOT NULL,
        iva REAL NOT NULL,
        total REAL NOT NULL,
        metodo_pago TEXT NOT NULL,
        id_usuario INTEGER NOT NULL,
        id_cuenta INTEGER,
        FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
        FOREIGN KEY (id_cuenta) REFERENCES cuenta_credito(id_cuenta)
    );
    CREATE TABLE IF NOT EXISTS detalle_venta (
        id_detalle INTEGER PRIMARY KEY AUTOINCREMENT,
        cantidad INTEGER NOT NULL,
        precio_unitario REAL NOT NULL,
        subtotal REAL NOT NULL,
        id_venta INTEGER NOT NULL,
        id_producto INTEGER NOT NULL,
        FOREIGN KEY (id_venta) REFERENCES venta(id_venta),
        FOREIGN KEY (id_producto) REFERENCES producto(id_producto)
    );
    """)
    # Usuario administrador inicial
    cursor.execute(
        "INSERT OR IGNORE INTO usuario (nombre, nombre_usuario, contrasena, rol) VALUES (?, ?, ?, ?)",
        ("Administrador", "admin", cifrar("admin123"), "administrador")
    )
    conexion.commit()
    conexion.close()

if __name__ == "__main__":
    crear_tablas()
    print("Base de datos creada correctamente")