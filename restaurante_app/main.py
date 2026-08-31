from pathlib import Path
import os

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante


os.system("cls")


OPCIONES_MENU = (
    ("1", "Registrar producto"),
    ("2", "Buscar producto"),
    ("3", "Actualizar producto"),
    ("4", "Eliminar producto"),
    ("5", "Listar productos"),
    ("6", "Registrar usuario"),
    ("7", "Buscar usuario"),
    ("8", "Actualizar usuario"),
    ("9", "Eliminar usuario"),
    ("10", "Listar usuarios"),
    ("11", "Vender producto a usuario"),
    ("12", "Consultar ventas de un usuario"),
    ("13", "Listar categorias unicas"),
    ("0", "Salir"),
)


def pedir_texto(mensaje: str) -> str:
    return input(mensaje).strip()


def mostrar_menu() -> None:
    print("\n===== RESTAURANTE APP =====")

    for numero, descripcion in OPCIONES_MENU:
        print(f"{numero}. {descripcion}")


def guardar_productos(
    archivo_servicio: ArchivoServicio,
    restaurante: Restaurante
) -> None:

    guardado = archivo_servicio.guardar_productos(
        restaurante.listar_productos()
    )

    if not guardado:
        print("No se pudieron guardar los productos.")


def guardar_usuarios(
    archivo_servicio: ArchivoServicio,
    restaurante: Restaurante
) -> None:

    guardado = archivo_servicio.guardar_usuarios(
        restaurante.listar_usuarios()
    )

    if not guardado:
        print("No se pudieron guardar los usuarios.")


def guardar_ventas(
    archivo_servicio: ArchivoServicio,
    restaurante: Restaurante
) -> None:

    guardado = archivo_servicio.guardar_ventas(
        restaurante.listar_ventas()
    )

    if not guardado:
        print("No se pudieron guardar las ventas.")


def registrar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- Registrar Producto ---")

    codigo = pedir_texto("Codigo: ")
    nombre = pedir_texto("Nombre: ")
    precio = pedir_texto("Precio: ")
    categoria = pedir_texto("Categoria: ")
    stock = pedir_texto("Stock: ")

    try:
        producto = Producto(
            codigo,
            nombre,
            float(precio),
            categoria,
            int(stock)
        )

        registrado = restaurante.registrar_producto(
            producto
        )

        if registrado:
            print(
                "Producto registrado correctamente."
            )

            guardar_productos(
                archivo_servicio,
                restaurante
            )

        else:
            print(
                "El codigo ya se encuentra registrado."
            )

    except ValueError as error:
        print(error)


def buscar_producto(
    restaurante: Restaurante
) -> None:

    print("\n--- Buscar Producto ---")

    codigo = pedir_texto(
        "Codigo del producto: "
    )

    producto = restaurante.buscar_producto(
        codigo
    )

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(producto)


def actualizar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- Actualizar Producto ---")

    codigo = pedir_texto(
        "Codigo del producto a actualizar: "
    )

    if restaurante.buscar_producto(codigo) is None:
        print("Producto no encontrado.")
        return

    nuevo_nombre = pedir_texto(
        "Nuevo nombre: "
    )

    nuevo_precio = pedir_texto(
        "Nuevo precio: "
    )

    nueva_categoria = pedir_texto(
        "Nueva categoria: "
    )

    nuevo_stock = pedir_texto(
        "Nuevo stock: "
    )

    try:
        actualizado = restaurante.actualizar_producto(
            codigo,
            nuevo_nombre,
            float(nuevo_precio),
            nueva_categoria,
            int(nuevo_stock)
        )

        if actualizado:
            print(
                "Producto actualizado correctamente."
            )

            guardar_productos(
                archivo_servicio,
                restaurante
            )

        else:
            print("Producto no encontrado.")

    except ValueError as error:
        print(error)


def eliminar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- Eliminar Producto ---")

    codigo = pedir_texto(
        "Codigo del producto: "
    )

    eliminado = restaurante.eliminar_producto(
        codigo
    )

    if eliminado:
        print(
            "Producto eliminado correctamente."
        )

        guardar_productos(
            archivo_servicio,
            restaurante
        )

    else:
        print(
            "No se puede eliminar el producto "
            "porque no existe o tiene ventas asociadas."
        )


def listar_productos(
    restaurante: Restaurante
) -> None:

    print("\n--- Lista de Productos ---")

    productos = restaurante.listar_productos()

    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    for indice, producto in enumerate(productos):
        print(
            f"{indice + 1}. {producto}"
        )

    primer_producto = productos[0]

    print(
        f"\nPrimer producto registrado: "
        f"{primer_producto.nombre}"
    )

    print(
        f"Total de productos: "
        f"{restaurante.contar_productos()}"
    )


def registrar_usuario(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- Registrar Usuario ---")

    identificacion = pedir_texto(
        "Identificacion: "
    )

    nombre = pedir_texto(
        "Nombre: "
    )

    try:
        usuario = Usuario(
            identificacion,
            nombre
        )

        registrado = restaurante.registrar_usuario(
            usuario
        )

        if registrado:
            print(
                "Usuario registrado correctamente."
            )

            guardar_usuarios(
                archivo_servicio,
                restaurante
            )

        else:
            print(
                "La identificacion ya se encuentra registrada."
            )

    except ValueError as error:
        print(error)


def buscar_usuario(
    restaurante: Restaurante
) -> None:

    print("\n--- Buscar Usuario ---")

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    usuario = restaurante.buscar_usuario(
        identificacion
    )

    if usuario is None:
        print("Usuario no encontrado.")
    else:
        print(usuario)


def actualizar_usuario(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- Actualizar Usuario ---")

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    if restaurante.buscar_usuario(
        identificacion
    ) is None:

        print("Usuario no encontrado.")
        return

    nuevo_nombre = pedir_texto(
        "Nuevo nombre: "
    )

    try:
        actualizado = restaurante.actualizar_usuario(
            identificacion,
            nuevo_nombre
        )

        if actualizado:
            print(
                "Usuario actualizado correctamente."
            )

            guardar_usuarios(
                archivo_servicio,
                restaurante
            )

        else:
            print("Usuario no encontrado.")

    except ValueError as error:
        print(error)


def eliminar_usuario(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- Eliminar Usuario ---")

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    eliminado = restaurante.eliminar_usuario(
        identificacion
    )

    if eliminado:
        print(
            "Usuario eliminado correctamente."
        )

        guardar_usuarios(
            archivo_servicio,
            restaurante
        )

    else:
        print(
            "Usuario no encontrado o tiene "
            "ventas asociadas."
        )


def listar_usuarios(
    restaurante: Restaurante
) -> None:

    print("\n--- Lista de Usuarios ---")

    usuarios = restaurante.listar_usuarios()

    if len(usuarios) == 0:
        print("No hay usuarios registrados.")
        return

    for indice, usuario in enumerate(usuarios):
        print(
            f"{indice + 1}. {usuario}"
        )


def vender_producto_a_usuario(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:

    print("\n--- Vender Producto a Usuario ---")

    codigo_producto = pedir_texto(
        "Codigo del producto: "
    )

    identificacion_usuario = pedir_texto(
        "Identificacion del usuario: "
    )

    cantidad = pedir_texto(
        "Cantidad a vender: "
    )

    try:
        cantidad = int(cantidad)

        producto = restaurante.buscar_producto(
            codigo_producto
        )

        usuario = restaurante.buscar_usuario(
            identificacion_usuario
        )

        if producto is None:
            print("Producto no encontrado.")
            return

        if usuario is None:
            print("Usuario no encontrado.")
            return

        if cantidad <= 0:
            print(
                "La cantidad debe ser mayor que cero."
            )
            return

        if producto.stock < cantidad:
            print(
                f"Stock insuficiente. "
                f"Stock disponible: {producto.stock}"
            )
            return

        vendido = restaurante.vender_producto(
            codigo_producto,
            identificacion_usuario,
            cantidad
        )

        if vendido:
            guardar_productos(
                archivo_servicio,
                restaurante
            )

            guardar_ventas(
                archivo_servicio,
                restaurante
            )

            print(
                "Venta realizada correctamente."
            )

            print(
                f"Usuario: {usuario.nombre}"
            )

            print(
                f"Producto: {producto.nombre}"
            )

            print(
                f"Cantidad vendida: {cantidad}"
            )

            print(
                f"Stock restante: {producto.stock}"
            )

        else:
            print(
                "No fue posible realizar la venta."
            )

    except ValueError as error:
        print(error)


def consultar_ventas_usuario(
    restaurante: Restaurante
) -> None:

    print(
        "\n--- Consultar Ventas de un Usuario ---"
    )

    identificacion = pedir_texto(
        "Identificacion del usuario: "
    )

    usuario = restaurante.buscar_usuario(
        identificacion
    )

    if usuario is None:
        print("Usuario no encontrado.")
        return

    ventas = restaurante.consultar_ventas_usuario(
        identificacion
    )

    if len(ventas) == 0:
        print(
            "El usuario no tiene ventas registradas."
        )
        return

    print(
        f"\nVentas realizadas por "
        f"{usuario.nombre}:"
    )

    for indice, venta in enumerate(ventas):
        producto = restaurante.buscar_producto(
            venta.producto_codigo
        )

        if producto is not None:
            print(
                f"{indice + 1}. "
                f"Producto: {producto.nombre} | "
                f"Codigo: {producto.codigo} | "
                f"Cantidad: {venta.cantidad}"
            )
        else:
            print(
                f"{indice + 1}. "
                f"Producto: {venta.producto_codigo} | "
                f"Cantidad: {venta.cantidad}"
            )


def listar_categorias_unicas(
    restaurante: Restaurante
) -> None:

    print("\n--- Categorias Unicas ---")

    categorias = (
        restaurante.obtener_categorias_unicas()
    )

    if len(categorias) == 0:
        print("No hay categorias registradas.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")

    categoria_consultada = pedir_texto(
        "\nConsultar si existe una categoria "
        "(Enter para omitir): "
    )

    if categoria_consultada:

        if restaurante.existe_categoria(
            categoria_consultada
        ):
            print(
                "La categoria existe "
                "en el restaurante."
            )
        else:
            print(
                "La categoria no existe "
                "en el restaurante."
            )


def ejecutar_menu() -> None:

    carpeta = (
        Path(__file__).resolve().parent
        / "datos"
    )

    ruta_productos = (
        carpeta / "productos.json"
    )

    ruta_usuarios = (
        carpeta / "usuarios.json"
    )

    ruta_ventas = (
        carpeta / "ventas.json"
    )

    archivo_servicio = ArchivoServicio(
        str(ruta_productos),
        str(ruta_usuarios),
        str(ruta_ventas)
    )

    productos = (
        archivo_servicio.cargar_productos()
    )

    usuarios = (
        archivo_servicio.cargar_usuarios()
    )

    ventas = (
        archivo_servicio.cargar_ventas()
    )

    restaurante = Restaurante(
        productos,
        usuarios,
        ventas
    )

    acciones = {
        "1": lambda: registrar_producto(
            restaurante,
            archivo_servicio
        ),

        "2": lambda: buscar_producto(
            restaurante
        ),

        "3": lambda: actualizar_producto(
            restaurante,
            archivo_servicio
        ),

        "4": lambda: eliminar_producto(
            restaurante,
            archivo_servicio
        ),

        "5": lambda: listar_productos(
            restaurante
        ),

        "6": lambda: registrar_usuario(
            restaurante,
            archivo_servicio
        ),

        "7": lambda: buscar_usuario(
            restaurante
        ),

        "8": lambda: actualizar_usuario(
            restaurante,
            archivo_servicio
        ),

        "9": lambda: eliminar_usuario(
            restaurante,
            archivo_servicio
        ),

        "10": lambda: listar_usuarios(
            restaurante
        ),

        "11": lambda: vender_producto_a_usuario(
            restaurante,
            archivo_servicio
        ),

        "12": lambda: consultar_ventas_usuario(
            restaurante
        ),

        "13": lambda: listar_categorias_unicas(
            restaurante
        ),
    }

    while True:

        mostrar_menu()

        opcion = pedir_texto(
            "Seleccione una opcion: "
        )

        if opcion == "0":
            print(
                "Gracias por usar Restaurante App."
            )
            break

        accion = acciones.get(opcion)

        if accion is None:
            print("Opcion invalida.")
        else:
            accion()


if __name__ == "__main__":
    ejecutar_menu()