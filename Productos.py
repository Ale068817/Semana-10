class Producto:
    def __init__(self, id_producto: str, nombre: str, cantidad: int, precio: float):
        if not id_producto.strip():
            raise ValueError("El ID del producto no puede estar vacío.")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        self.id = id_producto.strip()
        self.nombre = nombre.strip()
        self.cantidad = cantidad
        self.precio = round(precio, 2)

    def to_line(self) -> str:
        """Convierte el producto a una línea de texto para guardar en archivo."""
        return f"{self.id},{self.nombre},{self.cantidad},{self.precio}"

    @staticmethod
    def from_line(linea: str):
        """Crea un Producto a partir de una línea 'id,nombre,cantidad,precio'."""
        partes = linea.strip().split(',')
        if len(partes) != 4:
            raise ValueError(f"Línea inválida: {linea}")
        id_p, nombre, cant_str, prec_str = partes
        try:
            cantidad = int(cant_str)
            precio = float(prec_str)
        except ValueError as e:
            raise ValueError(f"Formato numérico inválido en línea: {linea}") from e
        return Producto(id_p, nombre, cantidad, precio)

    def __str__(self):
        return f"ID: {self.id} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio:.2f}"