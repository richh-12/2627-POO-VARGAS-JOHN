"""Punto de entrada principal del sistema de gestión de restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    """Crea objetos de modelos y servicios para demostrar el funcionamiento del sistema."""
    # Instanciamos el servicio principal del restaurante
    restaurante = Restaurante("Sabores del Sur")

    # Creamos productos del menú (platos y bebidas)
    plato_1 = Producto("Seco de Pollo", "Plato fuerte", 5.50)
    plato_2 = Producto("Encebollado", "Plato fuerte", 4.75)
    bebida_1 = Producto("Jugo de Mora", "Bebida", 1.50)
    postre_1 = Producto("Flan de Coco", "Postre", 2.25, disponible=False)

    # Agregamos los productos al menú del restaurante
    for producto in (plato_1, plato_2, bebida_1, postre_1):
        restaurante.agregar_producto(producto)

    # Creamos dos clientes y los registramos en el restaurante
    cliente_1 = Cliente("María López", mesa=3, telefono="0991234567")
    cliente_2 = Cliente("Carlos Pérez", mesa=7, telefono="0987654321")

    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # Mostramos el resumen general y el menú disponible
    print(restaurante)
    restaurante.mostrar_menu()

    # Asignamos productos a los pedidos de cada cliente
    print("\n=== Registro de Pedidos ===")
    restaurante.asignar_producto_a_cliente(cliente_1, plato_1)
    restaurante.asignar_producto_a_cliente(cliente_1, bebida_1)
    restaurante.asignar_producto_a_cliente(cliente_2, plato_2)
    restaurante.asignar_producto_a_cliente(cliente_2, postre_1)  # Producto agotado

    # Mostramos los clientes registrados y el detalle de cada pedido
    restaurante.mostrar_clientes()
    cliente_1.mostrar_pedido()
    cliente_2.mostrar_pedido()


if __name__ == "__main__":
    main()
