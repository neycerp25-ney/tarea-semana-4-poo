class Cliente:
    """Almacena los datos básicos de un cliente."""

    def __init__(self, identificacion, nombre, telefono):
        self.identificacion = identificacion
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []

    def agregar_pedido(self, pedido):
        """Guarda un pedido confirmado en el historial."""
        self.pedidos.append(pedido)

    def mostrar_historial(self):
        """Muestra los pedidos registrados para el cliente."""
        if not self.pedidos:
            print(f"{self.nombre} todavía no tiene pedidos.")
            return

        print(f"Historial de pedidos de {self.nombre}:")
        for numero, pedido in enumerate(self.pedidos, start=1):
            print(
                f"{numero}. {pedido['producto']} x {pedido['cantidad']} "
                f"- ${pedido['total']:.2f}"
            )

    def __str__(self):
        return (
            f"{self.identificacion} | {self.nombre} | "
            f"Teléfono: {self.telefono}"
        )
