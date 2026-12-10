"""Programa principal del enfoque de Programación Orientada a Objetos.

Importa la clase Mascota, instancia al menos dos objetos y ejecuta
sus métodos para demostrar el uso de clases, atributos y métodos.
"""

from mascota import Mascota


def main() -> None:
    """Función principal donde se crean y utilizan los objetos Mascota."""
    print("=== Sistema de Mascotas (Programación Orientada a Objetos) ===\n")

    # Creación de dos objetos (instancias) diferentes de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)

    # Ejecución de métodos para el primer objeto
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()
    print()

    # Ejecución de métodos para el segundo objeto
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()
