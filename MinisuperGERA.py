# archivo oficial .py para el proyecto yei

class Usuario:
    def __init__(self, id_usuario, nom_usuario, password, num_celular):
        self.id_usuario = id_usuario
        self.nom_usuario = nom_usuario
        self.password = password
        self.num_celular = num_celular

class Cliente:
    def __init__(self, id_cliente, nom_cliente, telefono):
                self.id_cliente = id_cliente
                self.nom_cliente = nom_cliente
                self.telefono = telefono

class Cuenta_Credito:
    def __init__(self, id_cliente, nom_cliente, monto):
                self.id_cliente = id_cliente
                self.nom_cliente = nom_cliente
                self.monto = monto

class Producto:
    def __init__(self, id_prod, cod_barras, desc, cant, precio_unidad):
                self.id_prod = id_prod
                self.cod_barras = cod_barras
                self.desc = desc
                self.cant = cant
                self.precio_unidad = precio_unidad

class Venta:
    def __init__(self, id_venta, id_cliente, id_usuario, fecha, hora, importe):
                self.id_venta = id_venta
                self.id_cliente = id_cliente
                self.id_usuario = id_usuario
                self.fecha = fecha
                self.hora = hora
                self.importe =importe

class Detalle_Venta:
    def __init__(self, id_detalle, id_venta, id_prod, cant, precio_unidad, subtotal):
                self.id_detalle = id_detalle
                self.id_venta = id_venta
                self.id_prod = id_prod
                self.cant = cant
                self.precio_unidad = precio_unidad
                self.subtotal = subtotal