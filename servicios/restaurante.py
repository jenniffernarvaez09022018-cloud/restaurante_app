# Importamos las clases que acabas de crear en la carpeta modelos
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante: str = nombre_restaurante
        # Aquí usamos LISTAS (tipos compuestos) para guardar múltiples objetos
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        """Agrega un producto a la lista del restaurante."""
        self.lista_productos.append(producto)
        print(f"[Sistema] Producto '{producto.nombre}' registrado con éxito.")

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Agrega un cliente a la lista del restaurante."""
        self.lista_clientes.append(cliente)
        print(f"[Sistema] Cliente '{cliente.nombre_completo}' registrado con éxito.")

    def mostrar_informacion_sistema(self) -> None:
        """Muestra en la consola todo lo que se ha guardado."""
        print(f"\n================ REPORTE: {self.nombre_restaurante.upper()} ================")
        
        print("\n--- MENÚ / PRODUCTOS ---")
        for prod in self.lista_productos:
            print(prod)  # Llama automáticamente al __str__ de tu producto

        print("\n--- CLIENTES REGISTRADOS ---")
        for cli in self.lista_clientes:
            print(cli)   # Llama automáticamente al __str__ de tu cliente
            
        print("\n==============================================================")