import tkinter as tk
from tkinter import messagebox, ttk
from datetime import date
from base_datos import conectar, cifrar, crear_tablas

class App:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Mini-super-GERA")
        self.ventana.geometry("800x600")
        self.usuario_actual = None
        self.carrito = []
        self.mostrar_login()

    def limpiar(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def mostrar_login(self):
        self.limpiar()
        tk.Label(self.ventana, text="Mini-super-GERA", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Label(self.ventana, text="Usuario").pack()
        self.campo_usuario = tk.Entry(self.ventana)
        self.campo_usuario.pack()
        tk.Label(self.ventana, text="Contraseña").pack()
        self.campo_contrasena = tk.Entry(self.ventana, show="*")
        self.campo_contrasena.pack()
        tk.Button(self.ventana, text="Iniciar sesión", command=self.iniciar_sesion).pack(pady=15)

    def iniciar_sesion(self):
        usuario = self.campo_usuario.get()
        contrasena = cifrar(self.campo_contrasena.get())
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id_usuario, nombre, rol FROM usuario WHERE nombre_usuario = ? AND contrasena = ?",
            (usuario, contrasena)
        )
        resultado = cursor.fetchone()
        conexion.close()
        if resultado:
            self.usuario_actual = resultado
            self.mostrar_menu()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    def mostrar_menu(self):
        self.limpiar()
        nombre = self.usuario_actual[1]
        rol = self.usuario_actual[2]
        tk.Label(self.ventana, text=f"Bienvenido, {nombre}", font=("Arial", 14, "bold")).pack(pady=10)
        tk.Label(self.ventana, text=f"Rol: {rol}").pack(pady=5)
        tk.Button(self.ventana, text="Cobro en caja", width=25, command=self.mostrar_caja).pack(pady=5)
        tk.Button(self.ventana, text="Productos", width=25, command=self.mostrar_productos).pack(pady=5)
        if rol == "administrador":
            tk.Button(self.ventana, text="Usuarios", width=25, command=self.mostrar_usuarios).pack(pady=5)
            tk.Button(self.ventana, text="Cuentas de crédito", width=25, command=self.mostrar_cuentas).pack(pady=5)
        tk.Button(self.ventana, text="Cerrar sesión", width=25, command=self.mostrar_login).pack(pady=5)

    # ---------- PRODUCTOS ----------
    def mostrar_productos(self):
        self.limpiar()
        tk.Label(self.ventana, text="Productos", font=("Arial", 14, "bold")).pack(pady=10)
        marco = tk.Frame(self.ventana)
        marco.pack()
        campos = ["Código de barras", "Nombre", "Costo", "Precio", "Stock", "Categoría"]
        self.entradas = {}
        for i, campo in enumerate(campos):
            tk.Label(marco, text=campo).grid(row=i, column=0, sticky="e", padx=5, pady=2)
            entrada = tk.Entry(marco, width=30)
            entrada.grid(row=i, column=1, padx=5, pady=2)
            self.entradas[campo] = entrada
        botones = tk.Frame(self.ventana)
        botones.pack(pady=10)
        tk.Button(botones, text="Registrar", command=self.registrar_producto).pack(side="left", padx=5)
        tk.Button(botones, text="Editar seleccionado", command=self.editar_producto).pack(side="left", padx=5)
        tk.Button(botones, text="Eliminar seleccionado", command=self.eliminar_producto).pack(side="left", padx=5)
        tk.Button(botones, text="Volver al menú", command=self.mostrar_menu).pack(side="left", padx=5)
        columnas = ("codigo", "nombre", "precio", "stock", "categoria")
        self.tabla = ttk.Treeview(self.ventana, columns=columnas, show="headings", height=10)
        for col in columnas:
            self.tabla.heading(col, text=col.capitalize())
        self.tabla.pack(fill="both", expand=True, padx=10, pady=10)
        self.tabla.bind("<<TreeviewSelect>>", self.cargar_seleccionado)
        self.actualizar_tabla_productos()

    def actualizar_tabla_productos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id_producto, codigo_barras, nombre, precio, stock, categoria FROM producto")
        for p in cursor.fetchall():
            self.tabla.insert("", "end", iid=p[0], values=(p[1], p[2], p[3], p[4], p[5]))
        conexion.close()

    def cargar_seleccionado(self, evento):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT codigo_barras, nombre, costo, precio, stock, categoria FROM producto WHERE id_producto = ?", (seleccion[0],))
        p = cursor.fetchone()
        conexion.close()
        if p:
            valores = dict(zip(["Código de barras", "Nombre", "Costo", "Precio", "Stock", "Categoría"], p))
            for campo, entrada in self.entradas.items():
                entrada.delete(0, "end")
                entrada.insert(0, valores[campo])

    def leer_formulario_producto(self):
        try:
            return (
                self.entradas["Código de barras"].get().strip(),
                self.entradas["Nombre"].get().strip(),
                float(self.entradas["Costo"].get()),
                float(self.entradas["Precio"].get()),
                int(self.entradas["Stock"].get()),
                self.entradas["Categoría"].get().strip(),
            )
        except ValueError:
            messagebox.showerror("Error", "Costo, precio y stock deben ser números")
            return None

    def registrar_producto(self):
        datos = self.leer_formulario_producto()
        if not datos or not datos[0] or not datos[1]:
            messagebox.showerror("Error", "Código de barras y nombre son obligatorios")
            return
        conexion = conectar()
        cursor = conexion.cursor()
        try:
            cursor.execute(
                "INSERT INTO producto (codigo_barras, nombre, costo, precio, stock, categoria) VALUES (?, ?, ?, ?, ?, ?)",
                datos
            )
            conexion.commit()
            messagebox.showinfo("Éxito", "Producto registrado")
        except Exception:
            messagebox.showerror("Error", "Ese código de barras ya existe")
        conexion.close()
        self.actualizar_tabla_productos()

    def editar_producto(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un producto de la tabla")
            return
        datos = self.leer_formulario_producto()
        if not datos:
            return
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE producto SET codigo_barras=?, nombre=?, costo=?, precio=?, stock=?, categoria=? WHERE id_producto=?",
            datos + (seleccion[0],)
        )
        conexion.commit()
        conexion.close()
        self.actualizar_tabla_productos()
        messagebox.showinfo("Éxito", "Producto actualizado")

    def eliminar_producto(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un producto de la tabla")
            return
        if messagebox.askyesno("Confirmar", "¿Eliminar el producto seleccionado?"):
            conexion = conectar()
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM producto WHERE id_producto = ?", (seleccion[0],))
            conexion.commit()
            conexion.close()
            self.actualizar_tabla_productos()

    # ---------- USUARIOS ----------
    def mostrar_usuarios(self):
        self.limpiar()
        tk.Label(self.ventana, text="Usuarios del personal", font=("Arial", 14, "bold")).pack(pady=10)
        marco = tk.Frame(self.ventana)
        marco.pack()
        campos = ["Nombre", "Teléfono", "Dirección", "Nombre de usuario", "Contraseña", "Rol (administrador/cajero)"]
        self.entradas_usuario = {}
        for i, campo in enumerate(campos):
            tk.Label(marco, text=campo).grid(row=i, column=0, sticky="e", padx=5, pady=2)
            entrada = tk.Entry(marco, width=30, show="*" if campo == "Contraseña" else "")
            entrada.grid(row=i, column=1, padx=5, pady=2)
            self.entradas_usuario[campo] = entrada
        botones = tk.Frame(self.ventana)
        botones.pack(pady=10)
        tk.Button(botones, text="Registrar usuario", command=self.registrar_usuario).pack(side="left", padx=5)
        tk.Button(botones, text="Eliminar seleccionado", command=self.eliminar_usuario).pack(side="left", padx=5)
        tk.Button(botones, text="Volver al menú", command=self.mostrar_menu).pack(side="left", padx=5)
        columnas = ("nombre", "usuario", "rol")
        self.tabla_usuarios = ttk.Treeview(self.ventana, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tabla_usuarios.heading(col, text=col.capitalize())
        self.tabla_usuarios.pack(fill="both", expand=True, padx=10, pady=10)
        self.actualizar_tabla_usuarios()

    def actualizar_tabla_usuarios(self):
        for fila in self.tabla_usuarios.get_children():
            self.tabla_usuarios.delete(fila)
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id_usuario, nombre, nombre_usuario, rol FROM usuario")
        for u in cursor.fetchall():
            self.tabla_usuarios.insert("", "end", iid=u[0], values=(u[1], u[2], u[3]))
        conexion.close()

    def registrar_usuario(self):
        e = self.entradas_usuario
        nombre = e["Nombre"].get().strip()
        usuario = e["Nombre de usuario"].get().strip()
        contrasena = e["Contraseña"].get()
        rol = e["Rol (administrador/cajero)"].get().strip().lower()
        if not nombre or not usuario or not contrasena or rol not in ("administrador", "cajero"):
            messagebox.showerror("Error", "Completa nombre, usuario, contraseña y rol válido")
            return
        conexion = conectar()
        cursor = conexion.cursor()
        try:
            cursor.execute(
                "INSERT INTO usuario (nombre, telefono, direccion, nombre_usuario, contrasena, rol) VALUES (?, ?, ?, ?, ?, ?)",
                (nombre, e["Teléfono"].get(), e["Dirección"].get(), usuario, cifrar(contrasena), rol)
            )
            conexion.commit()
            messagebox.showinfo("Éxito", "Usuario registrado")
        except Exception:
            messagebox.showerror("Error", "Ese nombre de usuario ya existe")
        conexion.close()
        self.actualizar_tabla_usuarios()

    def eliminar_usuario(self):
        seleccion = self.tabla_usuarios.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona un usuario de la tabla")
            return
        if int(seleccion[0]) == self.usuario_actual[0]:
            messagebox.showwarning("Aviso", "No puedes eliminar tu propio usuario")
            return
        if messagebox.askyesno("Confirmar", "¿Eliminar el usuario seleccionado?"):
            conexion = conectar()
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM usuario WHERE id_usuario = ?", (seleccion[0],))
            conexion.commit()
            conexion.close()
            self.actualizar_tabla_usuarios()

    # ---------- CUENTAS DE CRÉDITO ----------
    def mostrar_cuentas(self):
        self.limpiar()
        tk.Label(self.ventana, text="Cuentas de crédito", font=("Arial", 14, "bold")).pack(pady=10)
        marco = tk.Frame(self.ventana)
        marco.pack()
        campos = ["Nombre del cliente", "Contacto", "Límite de crédito"]
        self.entradas_cuenta = {}
        for i, campo in enumerate(campos):
            tk.Label(marco, text=campo).grid(row=i, column=0, sticky="e", padx=5, pady=2)
            entrada = tk.Entry(marco, width=30)
            entrada.grid(row=i, column=1, padx=5, pady=2)
            self.entradas_cuenta[campo] = entrada
        botones = tk.Frame(self.ventana)
        botones.pack(pady=10)
        tk.Button(botones, text="Registrar cuenta", command=self.registrar_cuenta).pack(side="left", padx=5)
        tk.Button(botones, text="Registrar pago", command=self.registrar_pago).pack(side="left", padx=5)
        tk.Button(botones, text="Volver al menú", command=self.mostrar_menu).pack(side="left", padx=5)
        columnas = ("cliente", "contacto", "limite", "saldo")
        self.tabla_cuentas = ttk.Treeview(self.ventana, columns=columnas, show="headings", height=8)
        for col in columnas:
            self.tabla_cuentas.heading(col, text=col.capitalize())
        self.tabla_cuentas.pack(fill="both", expand=True, padx=10, pady=10)
        self.actualizar_tabla_cuentas()

    def actualizar_tabla_cuentas(self):
        for fila in self.tabla_cuentas.get_children():
            self.tabla_cuentas.delete(fila)
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT cuenta_credito.id_cuenta, cliente.nombre, cliente.contacto,
                   cuenta_credito.limite_credito, cuenta_credito.saldo
            FROM cuenta_credito
            JOIN cliente ON cliente.id_cliente = cuenta_credito.id_cliente
        """)
        for c in cursor.fetchall():
            self.tabla_cuentas.insert("", "end", iid=c[0], values=(c[1], c[2], c[3], c[4]))
        conexion.close()

    def registrar_cuenta(self):
        e = self.entradas_cuenta
        nombre = e["Nombre del cliente"].get().strip()
        try:
            limite = float(e["Límite de crédito"].get())
        except ValueError:
            messagebox.showerror("Error", "El límite debe ser un número")
            return
        if not nombre:
            messagebox.showerror("Error", "El nombre del cliente es obligatorio")
            return
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO cliente (nombre, contacto) VALUES (?, ?)", (nombre, e["Contacto"].get()))
        id_cliente = cursor.lastrowid
        cursor.execute(
            "INSERT INTO cuenta_credito (limite_credito, saldo, fecha_alta, id_cliente) VALUES (?, 0, ?, ?)",
            (limite, str(date.today()), id_cliente)
        )
        conexion.commit()
        conexion.close()
        self.actualizar_tabla_cuentas()
        messagebox.showinfo("Éxito", "Cuenta de crédito registrada")

    def registrar_pago(self):
        seleccion = self.tabla_cuentas.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Selecciona una cuenta de la tabla")
            return
        ventana_pago = tk.Toplevel(self.ventana)
        ventana_pago.title("Registrar pago")
        tk.Label(ventana_pago, text="Monto del pago").pack(pady=5)
        campo_monto = tk.Entry(ventana_pago)
        campo_monto.pack(pady=5)
        def guardar():
            try:
                monto = float(campo_monto.get())
            except ValueError:
                messagebox.showerror("Error", "El monto debe ser un número")
                return
            conexion = conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "UPDATE cuenta_credito SET saldo = MAX(saldo - ?, 0), fecha_ultimo_pago = ? WHERE id_cuenta = ?",
                (monto, str(date.today()), seleccion[0])
            )
            conexion.commit()
            conexion.close()
            ventana_pago.destroy()
            self.actualizar_tabla_cuentas()
        tk.Button(ventana_pago, text="Guardar pago", command=guardar).pack(pady=10)

    # ---------- COBRO EN CAJA ----------
    def mostrar_caja(self):
        self.limpiar()
        self.carrito = []
        tk.Label(self.ventana, text="Cobro en caja", font=("Arial", 14, "bold")).pack(pady=10)
        marco = tk.Frame(self.ventana)
        marco.pack()
        tk.Label(marco, text="Código de barras").grid(row=0, column=0, padx=5)
        self.campo_codigo = tk.Entry(marco, width=25)
        self.campo_codigo.grid(row=0, column=1, padx=5)
        self.campo_codigo.bind("<Return>", lambda evento: self.agregar_al_carrito())
        tk.Label(marco, text="Cantidad").grid(row=0, column=2, padx=5)
        self.campo_cantidad = tk.Entry(marco, width=8)
        self.campo_cantidad.insert(0, "1")
        self.campo_cantidad.grid(row=0, column=3, padx=5)
        tk.Button(marco, text="Agregar", command=self.agregar_al_carrito).grid(row=0, column=4, padx=5)
        columnas = ("producto", "precio", "cantidad", "subtotal")
        self.tabla_carrito = ttk.Treeview(self.ventana, columns=columnas, show="headings", height=10)
        for col in columnas:
            self.tabla_carrito.heading(col, text=col.capitalize())
        self.tabla_carrito.pack(fill="both", expand=True, padx=10, pady=10)
        self.etiqueta_totales = tk.Label(self.ventana, text="Subtotal: $0.00   IVA (16%): $0.00   Total: $0.00", font=("Arial", 12, "bold"))
        self.etiqueta_totales.pack(pady=5)
        marco_pago = tk.Frame(self.ventana)
        marco_pago.pack(pady=5)
        tk.Label(marco_pago, text="Método de pago").pack(side="left", padx=5)
        self.metodo_pago = ttk.Combobox(marco_pago, values=["efectivo", "tarjeta", "credito"], state="readonly", width=12)
        self.metodo_pago.set("efectivo")
        self.metodo_pago.pack(side="left", padx=5)
        tk.Label(marco_pago, text="Cuenta de crédito (si aplica)").pack(side="left", padx=5)
        self.combo_cuentas = ttk.Combobox(marco_pago, state="readonly", width=25)
        self.combo_cuentas.pack(side="left", padx=5)
        self.cargar_cuentas_combo()
        botones = tk.Frame(self.ventana)
        botones.pack(pady=10)
        tk.Button(botones, text="Cobrar", width=15, command=self.cobrar).pack(side="left", padx=5)
        tk.Button(botones, text="Vaciar carrito", width=15, command=self.mostrar_caja).pack(side="left", padx=5)
        tk.Button(botones, text="Volver al menú", width=15, command=self.mostrar_menu).pack(side="left", padx=5)

    def cargar_cuentas_combo(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("""
            SELECT cuenta_credito.id_cuenta, cliente.nombre
            FROM cuenta_credito
            JOIN cliente ON cliente.id_cliente = cuenta_credito.id_cliente
        """)
        self.cuentas_combo = cursor.fetchall()
        conexion.close()
        self.combo_cuentas["values"] = [f"{c[0]} - {c[1]}" for c in self.cuentas_combo]

    def agregar_al_carrito(self):
        codigo = self.campo_codigo.get().strip()
        try:
            cantidad = int(self.campo_cantidad.get())
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número")
            return
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id_producto, nombre, precio, stock FROM producto WHERE codigo_barras = ?", (codigo,))
        producto = cursor.fetchone()
        conexion.close()
        if not producto:
            messagebox.showerror("Error", "Producto no encontrado")
            return
        id_producto, nombre, precio, stock = producto
        en_carrito = sum(item[3] for item in self.carrito if item[0] == id_producto)
        if en_carrito + cantidad > stock:
            messagebox.showerror("Error", f"Stock insuficiente. Disponible: {stock}")
            return
        self.carrito.append((id_producto, nombre, precio, cantidad))
        self.tabla_carrito.insert("", "end", values=(nombre, precio, cantidad, precio * cantidad))
        self.actualizar_totales()
        self.campo_codigo.delete(0, "end")
        self.campo_cantidad.delete(0, "end")
        self.campo_cantidad.insert(0, "1")

    def actualizar_totales(self):
        subtotal = sum(item[2] * item[3] for item in self.carrito)
        iva = subtotal * 0.16
        total = subtotal + iva
        self.etiqueta_totales.config(text=f"Subtotal: ${subtotal:.2f}   IVA (16%): ${iva:.2f}   Total: ${total:.2f}")
        return subtotal, iva, total

    def cobrar(self):
        if not self.carrito:
            messagebox.showwarning("Aviso", "El carrito está vacío")
            return
        subtotal, iva, total = self.actualizar_totales()
        metodo = self.metodo_pago.get()
        id_cuenta = None
        conexion = conectar()
        cursor = conexion.cursor()
        if metodo == "credito":
            if not self.combo_cuentas.get():
                messagebox.showerror("Error", "Selecciona la cuenta de crédito")
                conexion.close()
                return
            id_cuenta = int(self.combo_cuentas.get().split(" - ")[0])
            cursor.execute("SELECT limite_credito, saldo FROM cuenta_credito WHERE id_cuenta = ?", (id_cuenta,))
            limite, saldo = cursor.fetchone()
            if saldo + total > limite:
                messagebox.showerror("Error", "La venta supera el límite de crédito del cliente")
                conexion.close()
                return
        # Registrar la venta
        cursor.execute(
            "INSERT INTO venta (fecha, subtotal, iva, total, metodo_pago, id_usuario, id_cuenta) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (str(date.today()), subtotal, iva, total, metodo, self.usuario_actual[0], id_cuenta)
        )
        id_venta = cursor.lastrowid
        for id_producto, nombre, precio, cantidad in self.carrito:
            cursor.execute(
                "INSERT INTO detalle_venta (cantidad, precio_unitario, subtotal, id_venta, id_producto) VALUES (?, ?, ?, ?, ?)",
                (cantidad, precio, precio * cantidad, id_venta, id_producto)
            )
            # Actualizar inventario automáticamente (RF-09)
            cursor.execute("UPDATE producto SET stock = stock - ? WHERE id_producto = ?", (cantidad, id_producto))
        if metodo == "credito":
            cursor.execute("UPDATE cuenta_credito SET saldo = saldo + ? WHERE id_cuenta = ?", (total, id_cuenta))
        conexion.commit()
        conexion.close()
        messagebox.showinfo("Venta registrada", f"Venta #{id_venta} cobrada. Total: ${total:.2f}")
        self.mostrar_caja()

if __name__ == "__main__":
    crear_tablas()
    ventana = tk.Tk()
    App(ventana)
    ventana.mainloop()