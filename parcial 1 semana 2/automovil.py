"""Programa básico de Programación Orientada a Objetos en Python.

Representa un objeto del mundo real (Automóvil) mediante una clase con
atributos, métodos y la creación de múltiples objetos.
"""


class Automovil:
    """Clase que modela un automóvil del mundo real."""

    def __init__(self, marca: str, modelo: str, anio: int, color: str) -> None:
        """Inicializa los atributos del automóvil."""
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.kilometraje = 0
        self.encendido = False

    def mostrar_informacion(self) -> None:
        """Muestra en consola las características y el estado actual del automóvil."""
        estado = "Encendido" if self.encendido else "Apagado"
        print(f"--- Información del Automóvil ---")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Año: {self.anio}")
        print(f"Color: {self.color}")
        print(f"Kilometraje: {self.kilometraje} km")
        print(f"Estado: {estado}\n")

    def encender(self) -> None:
        """Enciende el automóvil si se encuentra apagado."""
        if not self.encendido:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} se ha encendido.")
        else:
            print(f"El {self.marca} {self.modelo} ya estaba encendido.")

    def apagar(self) -> None:
        """Apaga el automóvil si se encuentra encendido."""
        if self.encendido:
            self.encendido = False
            print(f"El {self.marca} {self.modelo} se ha apagado.")
        else:
            print(f"El {self.marca} {self.modelo} ya estaba apagado.")

    def conducir(self, kilometros: int) -> None:
        """Simula un recorrido sumando kilómetros si el automóvil está encendido."""
        if not self.encendido:
            print(
                f"No se puede conducir el {self.marca} {self.modelo} porque está apagado."
            )
            return

        if kilometros <= 0:
            print("La distancia a conducir debe ser mayor que cero.")
            return

        self.kilometraje += kilometros
        print(
            f"El {self.marca} {self.modelo} recorrió {kilometros} km. "
            f"Kilometraje total: {self.kilometraje} km."
        )


def main() -> None:
    """Función principal donde se crean y utilizan dos objetos Automovil."""
    # Creación del primer objeto
    auto_1 = Automovil("Toyota", "Corolla", 2022, "Gris")
    # Creación del segundo objeto
    auto_2 = Automovil("Chevrolet", "Spark", 2020, "Rojo")

    # Uso de métodos en el primer objeto
    auto_1.mostrar_informacion()
    auto_1.encender()
    auto_1.conducir(45)
    auto_1.apagar()
    auto_1.mostrar_informacion()

    # Uso de métodos en el segundo objeto
    auto_2.mostrar_informacion()
    auto_2.conducir(10)  # Intento de conducir estando apagado
    auto_2.encender()
    auto_2.conducir(25)
    auto_2.mostrar_informacion()


if __name__ == "__main__":
    main()
