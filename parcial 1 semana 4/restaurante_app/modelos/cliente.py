"""Módulo que define la entidad Cliente dentro del sistema de restaurante."""

from modelos.producto import Producto


class Cliente:
    """Representa a un cliente que realiza un pedido en el restaurante."""

    def __init__(self, nombre: str, mesa: int, telefono: str) -> None:
        """Inicializa los datos del cliente y su lista vacía de pedido."""
        self.nombre = nombre
        self.mesa = mesa
        self.telefono = telefono
        self.pedido: list[Producto] = []

    def agregar_al_pedido(self, producto: Producto) -> None:
        """Agrega un producto al pedido del cliente si se encuentra disponible."""
        if not producto.disponible:
            print(
                f"No se pudo agregar '{producto.nombre}' al pedido de {self.nombre} "
                "porque está agotado."
            )
            return

        self.pedido.append(producto)
        print(f"Producto '{producto.nombre}' agregado al pedido de {self.nombre}.")

    def calcular_total(self) -> float:
        """Calcula el monto total a pagar sumando los precios del pedido."""
        return sum(producto.precio for producto in self.pedido)

    def mostrar_pedido(self) -> None:
        """Muestra en consola el detalle del pedido del cliente y el total."""
        print(f"\n--- Pedido de {self.nombre} (Mesa {self.mesa}) ---")
        if not self.pedido:
            print("Sin productos registrados.")
            return

        for indice, producto in enumerate(self.pedido, start=1):
            print(f"{indice}. {producto.nombre} - ${producto.precio:.2f}")
        print(f"Total a pagar: ${self.calcular_total():.2f}")

    def __str__(self) -> str:
        """Retorna una representación en texto con la información del cliente."""
        return (
            f"Cliente: {self.nombre} | Mesa: {self.mesa} | "
            f"Teléfono: {self.telefono} | Productos pedidos: {len(self.pedido)}"
        )
