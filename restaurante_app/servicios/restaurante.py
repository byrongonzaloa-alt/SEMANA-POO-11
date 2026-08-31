from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class Restaurante:

    def __init__(
        self,
        productos: list[Producto] | None = None,
        usuarios: list[Usuario] | None = None,
        ventas: list[Venta] | None = None
    ) -> None:

        self._productos: list[Producto] = []
        self._usuarios: list[Usuario] = []
        self._ventas: list[Venta] = []

        if productos is not None:
            self.cargar_productos(productos)

        if usuarios is not None:
            self.cargar_usuarios(usuarios)

        if ventas is not None:
            self.cargar_ventas(ventas)

    # PRODUCTOS

    def cargar_productos(
        self,
        productos: list[Producto]
    ) -> None:
        self._productos = productos.copy()

    def registrar_producto(
        self,
        producto: Producto
    ) -> bool:

        if self.buscar_producto(producto.codigo) is not None:
            return False

        self._productos.append(producto)
        return True

    def buscar_producto(
        self,
        codigo: str
    ) -> Producto | None:

        codigo = codigo.strip()

        for producto in self._productos:
            if producto.codigo == codigo:
                return producto

        return None

    def actualizar_producto(
        self,
        codigo: str,
        nuevo_nombre: str,
        nuevo_precio: float,
        nueva_categoria: str,
        nuevo_stock: int
    ) -> bool:

        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        producto.nombre = nuevo_nombre
        producto.precio = nuevo_precio
        producto.categoria = nueva_categoria
        producto.stock = nuevo_stock

        return True

    def eliminar_producto(
        self,
        codigo: str
    ) -> bool:

        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        for venta in self._ventas:
            if venta.producto_codigo == producto.codigo:
                return False

        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self._productos.copy()

    def contar_productos(self) -> int:
        return len(self._productos)

    # USUARIOS

    def cargar_usuarios(
        self,
        usuarios: list[Usuario]
    ) -> None:
        self._usuarios = usuarios.copy()

    def registrar_usuario(
        self,
        usuario: Usuario
    ) -> bool:

        if self.buscar_usuario(
            usuario.identificacion
        ) is not None:
            return False

        self._usuarios.append(usuario)
        return True

    def buscar_usuario(
        self,
        identificacion: str
    ) -> Usuario | None:

        identificacion = identificacion.strip()

        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario

        return None

    def actualizar_usuario(
        self,
        identificacion: str,
        nuevo_nombre: str
    ) -> bool:

        usuario = self.buscar_usuario(
            identificacion
        )

        if usuario is None:
            return False

        usuario.nombre = nuevo_nombre
        return True

    def eliminar_usuario(
        self,
        identificacion: str
    ) -> bool:

        usuario = self.buscar_usuario(
            identificacion
        )

        if usuario is None:
            return False

        for venta in self._ventas:
            if venta.usuario_id == usuario.identificacion:
                return False

        self._usuarios.remove(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()

    # VENTAS

    def cargar_ventas(
        self,
        ventas: list[Venta]
    ) -> None:
        self._ventas = ventas.copy()

    def vender_producto(
        self,
        codigo_producto: str,
        identificacion_usuario: str,
        cantidad: int
    ) -> bool:

        usuario = self.buscar_usuario(
            identificacion_usuario
        )

        producto = self.buscar_producto(
            codigo_producto
        )

        if usuario is None:
            return False

        if producto is None:
            return False

        if cantidad <= 0:
            return False

        if producto.stock < cantidad:
            return False

        venta = Venta(
            usuario.identificacion,
            producto.codigo,
            cantidad
        )

        if not producto.vender(cantidad):
            return False

        self._ventas.append(venta)

        return True

    def consultar_ventas_usuario(
        self,
        identificacion_usuario: str
    ) -> list[Venta]:

        ventas_usuario: list[Venta] = []

        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)

        return ventas_usuario

    def listar_ventas(self) -> list[Venta]:
        return self._ventas.copy()

    # CATEGORIAS

    def obtener_categorias_unicas(
        self
    ) -> set[str]:

        categorias: set[str] = set()

        for producto in self._productos:
            categorias.add(producto.categoria)

        return categorias

    def existe_categoria(
        self,
        categoria: str
    ) -> bool:

        categoria = categoria.strip().lower()

        return any(
            producto.categoria.lower() == categoria
            for producto in self._productos
        )