import json
from pathlib import Path

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class ArchivoServicio:
    def __init__(
        self,
        ruta_productos: str = "datos/productos.json",
        ruta_usuarios: str = "datos/usuarios.json",
        ruta_ventas: str = "datos/ventas.json"
    ) -> None:
        self._ruta_productos = Path(ruta_productos)
        self._ruta_usuarios = Path(ruta_usuarios)
        self._ruta_ventas = Path(ruta_ventas)

    def cargar_productos(self) -> list[Producto]:
        try:
            with open(
                self._ruta_productos,
                "r",
                encoding="utf-8"
            ) as archivo:
                datos = json.load(archivo)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            print(
                "El archivo de productos no tiene "
                "un formato JSON valido."
            )
            return []

        except PermissionError:
            print(
                "No hay permisos suficientes para "
                "leer productos.json."
            )
            return []

        if not isinstance(datos, list):
            print(
                "El archivo de productos debe contener "
                "una lista."
            )
            return []

        productos: list[Producto] = []

        for item in datos:
            if not isinstance(item, dict):
                continue

            try:
                producto = Producto(
                    item["codigo"],
                    item["nombre"],
                    item["precio"],
                    item["categoria"],
                    item.get("stock", 0)
                )

                productos.append(producto)

            except KeyError:
                print(
                    "Producto incompleto en el archivo JSON."
                )

            except ValueError as error:
                print(
                    f"Producto invalido: {error}"
                )

        return productos

    def guardar_productos(
        self,
        productos: list[Producto]
    ) -> bool:

        datos = []

        for producto in productos:
            datos.append(
                producto.convertir_a_diccionario()
            )

        try:
            self._ruta_productos.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with open(
                self._ruta_productos,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except PermissionError:
            print(
                "No hay permisos suficientes para "
                "guardar productos.json."
            )
            return False

    def cargar_usuarios(self) -> list[Usuario]:
        try:
            with open(
                self._ruta_usuarios,
                "r",
                encoding="utf-8"
            ) as archivo:
                datos = json.load(archivo)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            print(
                "El archivo de usuarios no tiene "
                "un formato JSON valido."
            )
            return []

        except PermissionError:
            print(
                "No hay permisos suficientes para "
                "leer usuarios.json."
            )
            return []

        if not isinstance(datos, list):
            return []

        usuarios: list[Usuario] = []

        for item in datos:
            if not isinstance(item, dict):
                continue

            try:
                usuario = Usuario(
                    item["identificacion"],
                    item["nombre"]
                )

                usuarios.append(usuario)

            except KeyError:
                print(
                    "Usuario incompleto en el archivo JSON."
                )

            except ValueError as error:
                print(
                    f"Usuario invalido: {error}"
                )

        return usuarios

    def guardar_usuarios(
        self,
        usuarios: list[Usuario]
    ) -> bool:

        datos = []

        for usuario in usuarios:
            datos.append(
                usuario.convertir_a_diccionario()
            )

        try:
            self._ruta_usuarios.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with open(
                self._ruta_usuarios,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except PermissionError:
            print(
                "No hay permisos suficientes para "
                "guardar usuarios.json."
            )
            return False

    def cargar_ventas(self) -> list[Venta]:
        try:
            with open(
                self._ruta_ventas,
                "r",
                encoding="utf-8"
            ) as archivo:
                datos = json.load(archivo)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            print(
                "El archivo de ventas no tiene "
                "un formato JSON valido."
            )
            return []

        except PermissionError:
            print(
                "No hay permisos suficientes para "
                "leer ventas.json."
            )
            return []

        if not isinstance(datos, list):
            return []

        ventas: list[Venta] = []

        for item in datos:
            if not isinstance(item, dict):
                continue

            try:
                venta = Venta(
                    item["usuario_id"],
                    item["producto_codigo"],
                    item["cantidad"]
                )

                ventas.append(venta)

            except KeyError:
                print(
                    "Venta incompleta en el archivo JSON."
                )

            except ValueError as error:
                print(
                    f"Venta invalida: {error}"
                )

        return ventas

    def guardar_ventas(
        self,
        ventas: list[Venta]
    ) -> bool:

        datos = []

        for venta in ventas:
            datos.append(
                venta.convertir_a_diccionario()
            )

        try:
            self._ruta_ventas.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with open(
                self._ruta_ventas,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except PermissionError:
            print(
                "No hay permisos suficientes para "
                "guardar ventas.json."
            )
            return False