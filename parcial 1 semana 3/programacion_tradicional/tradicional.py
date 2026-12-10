"""Sistema de gestión de mascotas usando Programación Tradicional.

Este programa resuelve el registro y visualización de una mascota
empleando únicamente variables y funciones, sin clases ni objetos.
"""


def solicitar_edad() -> int:
    """Solicita la edad de la mascota por teclado y valida que sea un entero no negativo."""
    while True:
        entrada = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(entrada)
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            return edad
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número entero.")


def registrar_mascota() -> tuple[str, str, int]:
    """Solicita por teclado los datos básicos de la mascota y los retorna."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato): ").strip()
    edad = solicitar_edad()
    return nombre, especie, edad


def mostrar_informacion(nombre: str, especie: str, edad: int) -> None:
    """Muestra en consola la información registrada de la mascota de forma organizada."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("---------------------------------")


def main() -> None:
    """Función principal que coordina el registro y la visualización."""
    # Se almacenan los datos retornados en variables simples
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()

    # Se pasan las variables a la función encargada de mostrar los datos
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)


if __name__ == "__main__":
    main()
