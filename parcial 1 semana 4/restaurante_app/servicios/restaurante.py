"""Módulo de servicio que gestiona las operaciones principales del restaurante."""

from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra el menú de productos y los clientes registrados en el restaurante."""

    def __init__(self, nombre: str) -> None:
        """Inicializa el restaurante con su nombre, menú y lista de clientes."""
        self.nombre = nombre
        self.menu: list[Producto] = []
        self.clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        """Registra un nuevo producto dentro del menú del restaurante."""
        self.menu.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un nuevo cliente en el sistema del restaurante."""
        self.clientes.append(cliente)

    def asignar_producto_a_cliente(self, cliente: Cliente, producto: Producto) -> None:
        """Asigna un producto del menú al pedido de un cliente registrado."""
        if producto not in self.menu:
            print(f"El producto '{producto.nombre}' no pertenece al menú.")
            return
        cliente.agregar_al_pedido(producto)

    def mostrar_menu(self) -> None:
        """Imprime de forma organizada todos los productos del menú."""
        print(f"\n=== Menú de {self.nombre} ===")
        if not self.menu:
            print("No hay productos registrados en el menú.")
            return

        for indice, producto in enumerate(self.menu, start=1):
            print(f"{indice}. {producto}")

    def mostrar_clientes(self) -> None:
        """Imprime de forma organizada todos los clientes registrados."""
        print(f"\n=== Clientes registrados en {self.nombre} ===")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for indice, cliente in enumerate(self.clientes, start=1):
            print(f"{indice}. {cliente}")

    def __str__(self) -> str:
        """Retorna un resumen general del estado del restaurante."""
        return (
            f"Restaurante '{self.nombre}' | "
            f"Productos en menú: {len(self.menu)} | "
            f"Clientes registrados: {len(self.clientes)}"
        )
