class Producto:
    """Representa un producto disponible en el restaurante."""

    def __init__(self, codigo, nombre, categoria, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = float(precio)
        self.stock = int(stock)

    def esta_disponible(self, cantidad=1):
        """Comprueba si existe stock suficiente."""
        return cantidad > 0 and self.stock >= cantidad

    def actualizar_stock(self, cantidad):
        """Descuenta unidades cuando hay stock suficiente."""
        if self.esta_disponible(cantidad):
            self.stock -= cantidad
            return True
        return False

    def __str__(self):
        estado = "Disponible" if self.stock > 0 else "Agotado"
        return (
            f"{self.codigo} | {self.nombre} | {self.categoria} | "
            f"${self.precio:.2f} | Stock: {self.stock} | {estado}"
        )
