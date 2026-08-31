class Producto:
    def __init__(
        self,
        codigo: str,
        nombre: str,
        precio: float,
        categoria: str,
        stock: int = 0
    ) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.stock = stock

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El codigo no puede estar vacio.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede estar vacio.")
        self._nombre = valor.strip()

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float | str) -> None:
        if isinstance(valor, str):
            valor = valor.strip().replace("$", "")

        try:
            precio = float(valor)
        except (TypeError, ValueError) as error:
            raise ValueError(
                "El precio debe ser un numero valido."
            ) from error

        if precio <= 0:
            raise ValueError(
                "El precio debe ser mayor que cero."
            )

        self._precio = precio

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError(
                "La categoria no puede estar vacia."
            )
        self._categoria = valor.strip()

    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, valor: int | str) -> None:
        try:
            stock = int(valor)
        except (TypeError, ValueError) as error:
            raise ValueError(
                "El stock debe ser un numero entero."
            ) from error

        if stock < 0:
            raise ValueError(
                "El stock no puede ser negativo."
            )

        self._stock = stock

    @property
    def disponible(self) -> bool:
        return self.stock > 0

    @property
    def estado(self) -> str:
        if self.stock > 0:
            return "Disponible"
        return "Agotado"

    def vender(self, cantidad: int) -> bool:
        if cantidad <= 0:
            return False

        if cantidad > self.stock:
            return False

        self.stock -= cantidad
        return True

    def convertir_a_diccionario(self) -> dict:
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "precio": self.precio,
            "categoria": self.categoria,
            "stock": self.stock
        }

    def __str__(self) -> str:
        return (
            f"Codigo: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Precio: ${self.precio:.2f} | "
            f"Categoria: {self.categoria} | "
            f"Stock: {self.stock} | "
            f"Estado: {self.estado}"
        )