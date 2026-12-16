"""Módulo que define la entidad Producto dentro del sistema de restaurante."""


class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(
        self, nombre: str, categoria: str, precio: float, disponible: bool = True
    ) -> None:
        """Inicializa los atributos principales de un producto."""
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible: bool) -> None:
        """Actualiza el estado de disponibilidad del producto en el menú."""
        self.disponible = disponible

    def __str__(self) -> str:
        """Retorna una representación legible en texto del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"
