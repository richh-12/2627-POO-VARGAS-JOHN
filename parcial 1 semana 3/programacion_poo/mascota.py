"""Módulo que define la clase Mascota para el enfoque Orientado a Objetos."""

# Mapeo de especies comunes a su sonido característico
SONIDOS_POR_ESPECIE = {
    "perro": "¡Guau, guau!",
    "gato": "¡Miau!",
    "ave": "¡Pío, pío!",
    "loro": "¡Pío, pío!",
    "vaca": "¡Muuu!",
}


class Mascota:
    """Representa una mascota del mundo real mediante abstracción en POO."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """Inicializa los atributos básicos de la mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola los atributos actuales de la mascota."""
        print("--- Información de la Mascota ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")
        print("---------------------------------")

    def hacer_sonido(self) -> None:
        """Imprime el sonido característico según la especie de la mascota."""
        sonido = SONIDOS_POR_ESPECIE.get(
            self.especie.strip().lower(),
            "hace un sonido característico.",
        )
        print(f"{self.nombre} ({self.especie}): {sonido}")
