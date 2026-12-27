# Punto de entrada: crea objetos y coordina el sistema.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def ejecutar_sistema():
    restaurante = Restaurante("Sabores del Ecuador")

    # Crear y registrar productos del menú.
    restaurante.agregar_producto(
        Producto("P001", "Arroz con menestra", "Plato fuerte", 3.50, 10)
    )
    restaurante.agregar_producto(
        Producto("P002", "Jugo natural", "Bebida", 1.50, 15)
    )
    restaurante.agregar_producto(
        Producto("P003", "Ensalada vegetariana", "Entrada", 2.75, 8)
    )

    # Crear y registrar clientes.
    cliente1 = Cliente("C001", "María López", "0991234567")
    cliente2 = Cliente("C002", "Carlos Pérez", "0987654321")
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    print("=" * 55)
    print(f"SISTEMA DE GESTIÓN: {restaurante.nombre.upper()}")
    print("=" * 55)

    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

    # Demostrar el registro de pedidos.
    print("\nREGISTRO DE PEDIDOS")
    restaurante.registrar_pedido("C001", "P001", 2)
    restaurante.registrar_pedido("C001", "P002", 1)
    restaurante.registrar_pedido("C002", "P003", 2)

    print("\nHISTORIAL DE PEDIDOS")
    cliente1.mostrar_historial()
    cliente2.mostrar_historial()

    print("\nINVENTARIO ACTUALIZADO")
    restaurante.mostrar_productos()
    print("\nPrograma ejecutado correctamente.")


if __name__ == "__main__":
    ejecutar_sistema()
