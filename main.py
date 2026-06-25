# Importamos el servicio y los modelos para unirlos aquí
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def iniciar_programa():
    # 1. Creamos el restaurante principal
    mi_restaurante = Restaurante("Sabores del Ecuador")
    print("--- INICIALIZANDO REGISTROS ---")

    # 2. Creamos 2 productos usando la clase Producto (str, float, int)
    producto_uno = Producto("Encebollado Especial", 4.50, 30)
    producto_dos = Producto("Jugo de Naranjilla", 1.50, 50)

    # 3. Creamos 2 clientes usando la clase Cliente (str, str, bool)
    cliente_uno = Cliente("1725948372", "Luis Narváez", True)
    cliente_dos = Cliente("0918273645", "María Carmen", False)

    # 4. Los registramos en el servicio (aquí se meten a las listas)
    mi_restaurante.registrar_producto(producto_uno)
    mi_restaurante.registrar_producto(producto_dos)
    
    mi_restaurante.registrar_cliente(cliente_uno)
    mi_restaurante.registrar_cliente(cliente_dos)

    # 5. Imprimimos el reporte final
    mi_restaurante.mostrar_informacion_sistema()

# Esto arranca el programa al darle "Play" en VS Code
if __name__ == "__main__":
    iniciar_programa()