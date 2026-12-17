import tkinter as tk
from tkinter import messagebox, ttk
from datetime import date
from base_datos import conectar, cifrar, crear_tablas

# ---------- PALETA DE COLORES ----------
VERDE = "#1e7d46"        # color principal de la tienda
VERDE_OSCURO = "#145c33" # barra lateral y encabezados
VERDE_CLARO = "#e6f4ec"  # fondos suaves
FONDO = "#f4f6f5"        # fondo general
BLANCO = "#ffffff"
TEXTO = "#1f2937"
GRIS = "#6b7280"
ROJO = "#c0392b"

FUENTE_TITULO = ("Segoe UI", 20, "bold")
FUENTE_SUBTITULO = ("Segoe UI", 12, "bold")
FUENTE_NORMAL = ("Segoe UI", 11)
FUENTE_BOTON = ("Segoe UI", 11, "bold")

class App:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Mini-super-GERA")
        self.ventana.geometry("950x620")
        self.ventana.configure(bg=FONDO)
        self.usuario_actual = None
        self.carrito = []
        self.configurar_estilos()
        self.mostrar_login()

    def configurar_estilos(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Treeview", font=FUENTE_NORMAL, rowheight=28,
                         background=BLANCO, fieldbackground=BLANCO, foreground=TEXTO)
        estilo.configure("Treeview.Heading", font=FUENTE_BOTON,
                         background=VERDE_OSCURO, foreground=BLANCO)
        estilo.map("Treeview", background=[("selected", VERDE_CLARO)])
        estilo.configure("TCombobox", font=FUENTE_NORMAL)

    def limpiar(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def boton(self, padre, texto, comando, color=VERDE, ancho=18):
        return tk.Button(padre, text=texto, command=comando, width=ancho,
                         font=FUENTE_BOTON, bg=color, fg=BLANCO,
                         activebackground=VERDE_OSCURO, activeforeground=BLANCO,
                         relief="flat", cursor="hand2", pady=6)

    def campo(self, padre, etiqueta, fila, oculto=False):
        tk.Label(padre, text=etiqueta, font=FUENTE_NORMAL, bg=padre["bg"],
                 fg=TEXTO).grid(row=fila, column=0, sticky="e", padx=8, pady=5)
        entrada = tk.Entry(padre, width=32, font=FUENTE_NORMAL,
                           show="*" if oculto else "", relief="solid", bd=1)
        entrada.grid(row=fila, column=1, padx=8, pady=5, ipady=4)
        return entrada

    # ---------- LOGIN ----------
    def mostrar_login(self):
        self.limpiar()
        barra = tk.Frame(self.ventana, bg=VERDE_OSCURO, height=90)
        barra.pack(fill="x")
        tk.Label(barra, text="🛒  Mini-super-GERA", font=FUENTE_TITULO,
                 bg=VERDE_OSCURO, fg=BLANCO).pack(pady=25)
        tarjeta = tk.Frame(self.ventana, bg=BLANCO, padx=40, pady=30,
                           highlightbackground="#d1d5db", highlightthickness=1)
        tarjeta.pack(pady=50)
        tk.Label(tarjeta, text="Iniciar sesión", font=("Segoe UI", 16, "bold"),
                 bg=BLANCO, fg=TEXTO).pack(pady=(0, 20))
        tk.Label(tarjeta, text="Usuario", font=FUENTE_NORMAL, bg=BLANCO,
                 fg=GRIS).pack(anchor="w")
        self.campo_usuario = tk.Entry(tarjeta, width=30, font=FUENTE_NORMAL,
                                      relief="solid", bd=1)
        self.campo_usuario.pack(ipady=5, pady=(2, 12))
        tk.Label(tarjeta, text="Contraseña", font=FUENTE_NORMAL, bg=BLANCO,
                 fg=GRIS).pack(anchor="w")
        self.campo_contrasena = tk.Entry(tarjeta, width=30, font=FUENTE_NORMAL,
                                         show="*", relief="solid", bd=1)
        self.campo_contrasena.pack(ipady=5, pady=(2, 20))
        self.campo_contrasena.bind("<Return>", lambda e: self.iniciar_sesion())
        self.boton(tarjeta, "Entrar", self.iniciar_sesion, ancho=28).pack()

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
            self.mostrar_pantalla_principal()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    # ---------- ESTRUCTURA PRINCIPAL ----------
    def mostrar_pantalla_principal(self):
        self.limpiar()
        # Barra lateral
        lateral = tk.Frame(self.ventana, bg=VERDE_OSCURO, width=210)
        lateral.pack(side="left", fill="y")
        lateral.pack_propagate(False)
        tk.Label(lateral, text="🛒 Mini-super\nGERA", font=("Segoe UI", 16, "bold"),
                 bg=VERDE_OSCURO, fg=BLANCO, justify="left").pack(pady=25, padx=20, anchor="w")
        nombre = self.usuario_actual[1]
        rol = self.usuario_actual[2]
        tk.Label(lateral, text=f"{nombre}\n{rol.capitalize()}", font=FUENTE_NORMAL,
                 bg=VERDE_OSCURO, fg=VERDE_CLARO, justify="left").pack(padx=20, anchor="w", pady=(0, 25))
        opciones = [("💵  Cobro en caja", self.mostrar_caja),
                    ("📦  Productos", self.mostrar_productos)]
        if rol == "administrador":
            opciones.append(("👥  Usuarios", self.mostrar_usuarios))
            opciones.append(("💳  Cuentas de crédito", self.mostrar_cuentas))
        for texto, comando in opciones:
            tk.Button(lateral, text=texto, command=comando, font=FUENTE_BOTON,
                      bg=VERDE_OSCURO, fg=BLANCO, activebackground=VERDE,
                      activeforeground=BLANCO, relief="flat", anchor="w",
                      cursor="hand2", padx=20, pady=10).pack(fill="x")
        tk.Button(lateral, text="🚪  Cerrar sesión", command=self.mostrar_login,
                  font=FUENTE_BOTON, bg=VERDE_OSCURO, fg=BLANCO,
                  activebackground=ROJO, activeforeground=BLANCO, relief="flat",
                  anchor="w", cursor="hand2", padx=20, pady=10).pack(side="bottom", fill="x", pady=15)
        # Área de contenido
        self.contenido = tk.Frame(self.ventana, bg=FONDO)
        self.contenido.pack(side="right", fill="both", expand=True)
        self.mostrar_bienvenida()

    def limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    def titulo_seccion(self, texto):
        tk.Label(self.contenido, text=texto, font=("Segoe UI", 18, "bold"),
                 bg=FONDO, fg=TEXTO).pack(anchor="w", padx=25, pady=(20, 15))

    def mostrar_bienvenida(self):
        self.limpiar_contenido()
        self.titulo_seccion(f"Bienvenido, {self.usuario_actual[1]}")
        tk.Label(self.contenido, text="Elige una sección en el menú de la izquierda para empezar.",
                 font=FUENTE_NORMAL, bg=FONDO, fg=GRIS).pack(anchor="w", padx=25)

    def crear_tabla(self, columnas, titulos):
        tabla = ttk.Treeview(self.contenido, columns=columnas, show="headings", height=10)
        for col, titulo in zip(columnas, titulos):
            tabla.heading(col, text=titulo)
            tabla.column(col, anchor="center")
        tabla.pack(fill="both", expand=True, padx=25, pady=15)
        return tabla

    # ---------- PRODUCTOS ----------
    def mostrar_productos(self):
        self.limpiar_contenido()
        self.titulo_seccion("📦 Productos")
        marco = tk.Frame(self.contenido, bg=FONDO)
        marco.pack(padx=25, anchor="w")
        campos = ["Código de barras", "Nombre", "Costo", "Precio", "Stock", "Categoría"]
        self.entradas = {}
        for i, campo in enumerate(campos):
            self.entradas[campo] = self.campo(marco, campo, i)
        botones = tk.Frame(self.contenido, bg=FONDO)
        botones.pack(padx=25, pady=10, anchor="w")
        self.boton(botones, "Registrar", self.registrar_producto).pack(side="left", padx=4)
        self.boton(botones, "Editar", self.editar_producto).pack(side="left", padx=4)
        self.boton(botones, "Eliminar", self.eliminar_producto, color=ROJO).pack(side="left", padx=4)
        self.tabla = self.crear_tabla(
            ("codigo", "nombre", "precio", "stock", "categoria"),
            ("Código", "Nombre", "Precio", "Stock", "Categoría"))
        self.tabla.bind("<<TreeviewSelect>>", self.cargar_seleccionado)
        self.actualizar_tabla_productos()

    def actualizar_tabla_productos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id_producto, codigo_barras, nombre, precio, stock, categoria FROM producto")
        for p in cursor.fetchall():
            self.tabla.insert("", "end", iid=p[0], values=(p[1], p[2], f"${p[3]:.2f}", p[4], p[5]))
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
        self.limpiar_contenido()
        self.titulo_seccion("👥 Usuarios del personal")
        marco = tk.Frame(self.contenido, bg=FONDO)
        marco.pack(padx=25, anchor="w")
        campos = ["Nombre", "Teléfono", "Dirección", "Nombre de usuario", "Contraseña", "Rol (administrador/cajero)"]
        self.entradas_usuario = {}
        for i, campo in enumerate(campos):
            self.entradas_usuario[campo] = self.campo(marco, campo, i, oculto=(campo == "Contraseña"))
        botones = tk.Frame(self.contenido, bg=FONDO)
        botones.pack(padx=25, pady=10, anchor="w")
        self.boton(botones, "Registrar usuario", self.registrar_usuario, ancho=20).pack(side="left", padx=4)
        self.boton(botones, "Eliminar", self.eliminar_usuario, color=ROJO).pack(side="left", padx=4)
        self.tabla_usuarios = self.crear_tabla(
            ("nombre", "usuario", "rol"), ("Nombre", "Usuario", "Rol"))
        self.actualizar_tabla_usuarios()

    def actualizar_tabla_usuarios(self):
        for fila in self.tabla_usuarios.get_children():
            self.tabla_usuarios.delete(fila)
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id_usuario, nombre, nombre_usuario, rol FROM usuario")
        for u in cursor.fetchall():
            self.tabla_usuarios.insert("", "end", iid=u[0], values=(u[1], u[2], u[3].capitalize()))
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
        self.limpiar_contenido()
        self.titulo_seccion("💳 Cuentas de crédito")
        marco = tk.Frame(self.contenido, bg=FONDO)
        marco.pack(padx=25, anchor="w")
        campos = ["Nombre del cliente", "Contacto", "Límite de crédito"]
        self.entradas_cuenta = {}
        for i, campo in enumerate(campos):
            self.entradas_cuenta[campo] = self.campo(marco, campo, i)
        botones = tk.Frame(self.contenido, bg=FONDO)
        botones.pack(padx=25, pady=10, anchor="w")
        self.boton(botones, "Registrar cuenta", self.registrar_cuenta, ancho=20).pack(side="left", padx=4)
        self.boton(botones, "Registrar pago", self.registrar_pago, ancho=20).pack(side="left", padx=4)
        self.tabla_cuentas = self.crear_tabla(
            ("cliente", "contacto", "limite", "saldo"),
            ("Cliente", "Contacto", "Límite", "Saldo"))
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
            self.tabla_cuentas.insert("", "end", iid=c[0],
                                      values=(c[1], c[2], f"${c[3]:.2f}", f"${c[4]:.2f}"))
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
        ventana_pago.configure(bg=BLANCO)
        tk.Label(ventana_pago, text="Monto del pago", font=FUENTE_NORMAL,
                 bg=BLANCO).pack(pady=10, padx=30)
        campo_monto = tk.Entry(ventana_pago, font=FUENTE_NORMAL, relief="solid", bd=1)
        campo_monto.pack(padx=30, ipady=4)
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
        self.boton(ventana_pago, "Guardar pago", guardar, ancho=20).pack(pady=15)

    # ---------- COBRO EN CAJA ----------
    def mostrar_caja(self):
        self.limpiar_contenido()
        self.carrito = []
        self.titulo_seccion("💵 Cobro en caja")
        marco = tk.Frame(self.contenido, bg=FONDO)
        marco.pack(padx=25, anchor="w")
        tk.Label(marco, text="Código de barras", font=FUENTE_NORMAL, bg=FONDO).grid(row=0, column=0, padx=5)
        self.campo_codigo = tk.Entry(marco, width=25, font=FUENTE_NORMAL, relief="solid", bd=1)
        self.campo_codigo.grid(row=0, column=1, padx=5, ipady=4)
        self.campo_codigo.bind("<Return>", lambda evento: self.agregar_al_carrito())
        self.campo_codigo.focus_set()
        tk.Label(marco, text="Cantidad", font=FUENTE_NORMAL, bg=FONDO).grid(row=0, column=2, padx=5)
        self.campo_cantidad = tk.Entry(marco, width=8, font=FUENTE_NORMAL, relief="solid", bd=1)
        self.campo_cantidad.insert(0, "1")
        self.campo_cantidad.grid(row=0, column=3, padx=5, ipady=4)
        self.boton(marco, "Agregar", self.agregar_al_carrito, ancho=12).grid(row=0, column=4, padx=8)
        self.tabla_carrito = self.crear_tabla(
            ("producto", "precio", "cantidad", "subtotal"),
            ("Producto", "Precio", "Cantidad", "Subtotal"))
        # Panel de totales
        panel = tk.Frame(self.contenido, bg=VERDE_CLARO, padx=20, pady=12)
        panel.pack(fill="x", padx=25)
        self.etiqueta_totales = tk.Label(panel, text="Subtotal: $0.00    IVA (16%): $0.00",
                                         font=FUENTE_NORMAL, bg=VERDE_CLARO, fg=TEXTO)
        self.etiqueta_totales.pack(side="left")
        self.etiqueta_total = tk.Label(panel, text="TOTAL: $0.00",
                                       font=("Segoe UI", 20, "bold"), bg=VERDE_CLARO, fg=VERDE_OSCURO)
        self.etiqueta_total.pack(side="right")
        marco_pago = tk.Frame(self.contenido, bg=FONDO)
        marco_pago.pack(padx=25, pady=12, anchor="w")
        tk.Label(marco_pago, text="Método de pago", font=FUENTE_NORMAL, bg=FONDO).pack(side="left", padx=5)
        self.metodo_pago = ttk.Combobox(marco_pago, values=["efectivo", "tarjeta", "credito"],
                                        state="readonly", width=12, font=FUENTE_NORMAL)
        self.metodo_pago.set("efectivo")
        self.metodo_pago.pack(side="left", padx=5)
        tk.Label(marco_pago, text="Cuenta de crédito (si aplica)", font=FUENTE_NORMAL,
                 bg=FONDO).pack(side="left", padx=5)
        self.combo_cuentas = ttk.Combobox(marco_pago, state="readonly", width=25, font=FUENTE_NORMAL)
        self.combo_cuentas.pack(side="left", padx=5)
        self.cargar_cuentas_combo()
        botones = tk.Frame(self.contenido, bg=FONDO)
        botones.pack(padx=25, anchor="w")
        self.boton(botones, "💵 Cobrar", self.cobrar, ancho=16).pack(side="left", padx=4)
        self.boton(botones, "Vaciar carrito", self.mostrar_caja, color=GRIS, ancho=16).pack(side="left", padx=4)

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
        self.tabla_carrito.insert("", "end",
                                  values=(nombre, f"${precio:.2f}", cantidad, f"${precio * cantidad:.2f}"))
        self.actualizar_totales()
        self.campo_codigo.delete(0, "end")
        self.campo_cantidad.delete(0, "end")
        self.campo_cantidad.insert(0, "1")
        self.campo_codigo.focus_set()

    def actualizar_totales(self):
        subtotal = sum(item[2] * item[3] for item in self.carrito)
        iva = subtotal * 0.16
        total = subtotal + iva
        self.etiqueta_totales.config(text=f"Subtotal: ${subtotal:.2f}    IVA (16%): ${iva:.2f}")
        self.etiqueta_total.config(text=f"TOTAL: ${total:.2f}")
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