\# Mini-super-GERA



Sistema de escritorio para la gestión de un mini-súper / tienda de abarrotes, desarrollado como proyecto de la materia Ingeniería de Software (grupo 3-5, Equipo 4).



\## Descripción



Mini-super-GERA permite llevar el control de una tienda mediana desde una computadora en caja: inventario de productos, usuarios del personal, cuentas de crédito de clientes frecuentes y cobro de ventas. Lo usan únicamente el administrador y los cajeros; los clientes no acceden al sistema.



\## Funcionalidades



\- Inicio y cierre de sesión con roles (administrador y cajero).

\- Productos: registrar, editar, eliminar y consultar precios y existencias.

\- Usuarios: registrar y eliminar cuentas del personal (solo administrador).

\- Cuentas de crédito: registrar clientes con límite de crédito, consultar saldos y registrar pagos (solo administrador).

\- Cobro en caja: agregar productos por código de barras, cálculo automático de subtotal, IVA (16%) y total, pago en efectivo, tarjeta o crédito.

\- Actualización automática del inventario después de cada venta.

\- Validación del límite de crédito antes de vender a crédito.

\- Contraseñas almacenadas cifradas con SHA-256.



\## Tecnologías



\- Python 3 con Tkinter para la interfaz gráfica.

\- SQLite para la base de datos (se crea automáticamente en el archivo minisuper.db).



\## Cómo ejecutar



1\. Instalar Python 3 desde python.org.

2\. Clonar este repositorio:

&#x20;  git clone https://github.com/byrubykc/Mini-super-GERA.git

3\. Entrar a la carpeta y ejecutar:

&#x20;  python main.py

4\. Iniciar sesión con el usuario administrador inicial:

&#x20;  - Usuario: admin

&#x20;  - Contraseña: admin123



La base de datos y sus tablas se crean solas la primera vez que se ejecuta el programa.



\## Estructura del proyecto



\- main.py: ventana principal y pantallas del sistema (login, menú, productos, usuarios, cuentas de crédito y cobro en caja).

\- base\_datos.py: creación de las tablas y conexión a la base de datos.

\- MinisuperGERA.py: clases del modelo (Usuario, Cliente, Cuenta\_Credito, Producto, Venta, Detalle\_Venta).

\- docs/: documentos del proyecto (definición, requisitos, casos de uso, diagrama entidad-relación y metodología).



\## Integrantes del equipo



\- Alexa Rubi Aramburo Torres

\- Edgar Fernando Flores Alvarez

\- Alexander Gonzalez Gaspar

\- Giovanni David Sanchez Vega

