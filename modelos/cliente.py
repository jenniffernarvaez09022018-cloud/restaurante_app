class Cliente:
    # Constructor para los datos del cliente
    def __init__(self, cedula: str, nombre_completo: str, es_frecuente: bool):
        self.cedula: str = cedula                  # Tipo str
        self.nombre_completo: str = nombre_completo # Tipo str
        self.es_frecuente: bool = es_frecuente     # Tipo bool (True/False)

    # Método para representar al cliente como texto limpio
    def __str__(self) -> str:
        tipo = "Cliente Frecuente" if self.es_frecuente else "Cliente Regular"
        return f"Cliente: {self.nombre_completo} [CI: {self.cedula}] - {tipo}"