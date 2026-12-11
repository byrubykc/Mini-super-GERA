# archivo oficial .py para el proyecto yei

# Quiero hacer primero que nada la función para hashear las contraseñas
import hashlib
import random
import sal
def hash_password(pwd, *args): # argumento 'args' a insertar debe ser la posición de la sal en la tupla
    sal_num = args
    if sal_num:
        pwd_hash = hashlib.sha256((pwd+sal[sal_num]).encode('utf-8')).hexdigest()
        return pwd_hash
    else:
        pwd_hash = hashlib.sha256((pwd).encode('utf-8')).hexdigest()
        return pwd_hash

class Usuario:
    def __init__(self, id_usuario, nom_usuario, password, num_celular):
        self._id_usuario = id_usuario
        self._nom_usuario = nom_usuario
        self._password = password
        self._num_celular = num_celular

    # getters: leer los valores de un atributo
    def get_id_usuario(self):
        return self._id_usuario

    def get_nom_usuario(self):
        return self._nom_usuario

    def get_password(self):
        return self._password

    def get_num_celular(self):
        return self._num_celular

    # setters: modificar los valores de un atributo
    def set_nom_usuario(self, nom_usuario):
        self._nom_usuario = nom_usuario

    def set_num_celular(self, num_celular):
        self._num_celular = num_celular

    def set_nom_usuario(self, nom_usuario):
            self._nom_usuario = nom_usuario

class Cliente:
    def __init__(self, id_cliente, nom_cliente, telefono):
        self._id_cliente = id_cliente
        self._nom_cliente = nom_cliente
        self._telefono = telefono

    # getters
    def get_id_cliente(self):
        return self._id_cliente

    def get_nom_cliente(self):
        return self._nom_cliente

    def get_telefono(self):
        return self._telefono

    # setters
    def set_nom_cliente(self, nom_cliente):
        self._nom_cliente = nom_cliente

    def set_telefono(self, telefono):
        self._telefono = telefono

class Cuenta_Credito(Cliente):# la clase dentro del paréntesis es la clase padre de esta clase
    def __init__(self, id_cliente, nom_cliente, monto):
        self._id_cliente = id_cliente
        self._nom_cliente = nom_cliente
        self._monto = monto

    # getters
    def get_id_cliente(self):
        return self._id_cliente

    def get_nom_cliente(self):
        return self._nom_cliente

    def get_monto(self):
        return self._monto

class Producto:
    def __init__(self, id_prod, cod_barras, desc, cant, precio_unidad):
        self._id_prod = id_prod
        self._cod_barras = cod_barras
        self._desc = desc
        self._cant = cant
        self._precio_unidad = precio_unidad

    # getters
    def get_id_prod(self):
        return self._id_prod

    def get_cod_barras(self):
        return self._cod_barras

    def get_desc(self):
        return self._desc

    def get_cant(self):
        return self._cant

    def get_precio_unidad(self):
        return self._precio_unidad

    # setters
    def set_cod_barras(self, cod_barras):
        self._cod_barras = cod_barras

    def set_desc(self, desc):
        self._desc = desc

    def set_cant(self, cant):
        self._cant = cant

    def set_precio_unidad(self, precio_unidad):
        self._precio_unidad = precio_unidad

class Venta:
    def __init__(self, id_venta, id_cliente, id_usuario, fecha, hora, importe):
        self._id_venta = id_venta
        self._id_cliente = id_cliente
        self._id_usuario = id_usuario
        self._fecha = fecha
        self._hora = hora
        self._importe =importe

    # getters
    def get_id_venta(self):
        return self._id_venta

    def get_id_cliente(self):
        return self._id_cliente

    def get_id_usuario(self):
        return self._id_usuario

    def get_fecha(self):
        return self._fecha

    def get_hora(self):
        return self._hora

    def get_importe(self):
        return self._importe

class Detalle_Venta(Venta):
    def __init__(self, id_detalle, id_venta, id_prod, cant, precio_unidad, subtotal):
        self._id_detalle = id_detalle
        self._id_venta = id_venta
        self._id_prod = id_prod
        self._cant = cant
        self._precio_unidad = precio_unidad
        self._subtotal = subtotal

    # getters
    def get_id_detalle(self):
        return self._id_detalle

    def get_id_venta(self):
        return self._id_venta

    def get_id_prod(self):
        return self._id_prod

    def get_cant(self):
        return self._cant

    def get_precio_unidad(self):
        return self._precio_unidad

    def get_subtotal(self):
        return self._subtotal