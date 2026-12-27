class Restaurante:
    """Administra el catálogo, los clientes y los pedidos."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un producto sin permitir códigos duplicados."""
        if any(p.codigo == producto.codigo for p in self.productos):
            print(f"Ya existe un producto con código {producto.codigo}.")
            return False
        self.productos.append(producto)
        return True

    def registrar_cliente(self, cliente):
        """Registra un cliente sin permitir identificaciones duplicadas."""
        if any(c.identificacion == cliente.identificacion for c in self.clientes):
            print(f"Ya existe un cliente con identificación {cliente.identificacion}.")
            return False
        self.clientes.append(cliente)
        return True

    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def buscar_cliente(self, identificacion):
        for cliente in self.clientes:
            if cliente.identificacion == identificacion:
                return cliente
        return None

    def mostrar_productos(self):
        print(f"\nCATÁLOGO DE {self.nombre.upper()}")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print(f"\nCLIENTES DE {self.nombre.upper()}")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(cliente)

    def registrar_pedido(self, identificacion_cliente, codigo_producto, cantidad):
        """Valida los datos, registra el pedido y actualiza el inventario."""
        if not isinstance(cantidad, int) or cantidad <= 0:
            print("La cantidad debe ser un entero mayor que cero.")
            return False

        cliente = self.buscar_cliente(identificacion_cliente)
        producto = self.buscar_producto(codigo_producto)

        if cliente is None:
            print("No se puede registrar el pedido: cliente no encontrado.")
            return False
        if producto is None:
            print("No se puede registrar el pedido: producto no encontrado.")
            return False
        if not producto.actualizar_stock(cantidad):
            print(f"Stock insuficiente para {producto.nombre}.")
            return False

        total = producto.precio * cantidad
        cliente.agregar_pedido({
            "producto": producto.nombre,
            "cantidad": cantidad,
            "total": total
        })
        print(
            f"Pedido registrado para {cliente.nombre}: {cantidad} x "
            f"{producto.nombre}. Total: ${total:.2f}"
        )
        return True
