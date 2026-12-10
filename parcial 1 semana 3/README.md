# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** John Vargas

## Descripción de los programas desarrollados

En esta actividad se implementó un sistema básico de gestión de mascotas (nombre, especie y edad) utilizando dos paradigmas distintos en Python:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**
   - Resuelve el problema únicamente con variables y funciones (`solicitar_edad`, `registrar_mascota`, `mostrar_informacion` y `main`), sin emplear clases ni objetos.
   - Solicita los datos de la mascota por teclado y los muestra de forma ordenada en consola.

2. **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):**
   - Separa la definición del modelo en `mascota.py` mediante la clase `Mascota`, con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
   - En `main.py` se instancian dos objetos (`mascota_1` y `mascota_2`) y se ejecutan sus métodos.

## Estructura del proyecto

```text
parcial 1 semana 3/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Cómo ejecutar los programas

Desde la carpeta `parcial 1 semana 3`:

- **Programación Tradicional:**
  ```bash
  python programacion_tradicional/tradicional.py
  ```

- **Programación Orientada a Objetos:**
  ```bash
  python programacion_poo/main.py
  ```

## Reflexión: Programación Tradicional vs. Programación Orientada a Objetos

Al desarrollar la misma solución con ambos enfoques se evidencian diferencias claras en la organización del código y en el manejo de los datos:

- **Organización y modularidad:** En la programación tradicional, los datos (variables) y las operaciones (funciones) están separados; si el sistema creciera para manejar muchas mascotas, habría que gestionar múltiples variables o listas y pasarlas manualmente entre funciones. En cambio, la Programación Orientada a Objetos agrupa los datos (atributos) y los comportamientos (métodos) dentro de una misma unidad lógica (`Mascota`), además de permitir separar la definición de la clase (`mascota.py`) de su ejecución (`main.py`).
- **Reutilización y escalabilidad:** Con POO, crear una nueva mascota consiste simplemente en instanciar otro objeto de la clase `Mascota`, sin duplicar lógica ni variables sueltas. Cada objeto mantiene su propio estado de forma independiente.
- **Abstracción:** La clase `Mascota` modela directamente un concepto del mundo real, lo que hace que el código sea más intuitivo, legible y fácil de mantener conforme aumentan los requisitos del programa.
