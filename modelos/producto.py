class Producto:
    # El constructor __init__ define los datos del producto al ser creado
    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre: str = nombre      # Tipo str (texto)
        self.precio: float = precio    # Tipo float (decimal)
        self.stock: int = stock        # Tipo int (entero)

    # Este método especial define cómo se verá el producto si lo imprimimos
    def __str__(self) -> str:
        return f"Plato/Bebida: {self.nombre} | Precio: ${self.precio:.2f} | Stock: {self.stock} und."