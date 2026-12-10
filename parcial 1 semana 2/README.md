# Tarea Semana 2: Clases y Objetos en Python

## Descripción
Actividad correspondiente a la **Semana 2** de la asignatura **Programación Orientada a Objetos (POO)**. El objetivo es aplicar los fundamentos de abstracción, clases, atributos, métodos e instanciación de objetos mediante un programa sencillo en Python que represente un elemento del mundo real.

## Archivo del proyecto
- `automovil.py`: Programa principal que define la clase `Automovil` y demuestra su funcionamiento creando y utilizando dos objetos distintos.

## Estructura de la clase `Automovil`

### Atributos
- `marca` (`str`): Marca del vehículo.
- `modelo` (`str`): Modelo del vehículo.
- `anio` (`int`): Año de fabricación.
- `color` (`str`): Color del vehículo.
- `kilometraje` (`int`): Distancia acumulada recorrida en kilómetros (inicia en `0`).
- `encendido` (`bool`): Estado del motor (`False` por defecto).

### Métodos
- `mostrar_informacion()`: Muestra en consola las características y el estado actual del automóvil.
- `encender()`: Cambia el estado de `encendido` a `True` si el automóvil estaba apagado.
- `apagar()`: Cambia el estado de `encendido` a `False` si el automóvil estaba encendido.
- `conducir(kilometros)`: Incrementa el `kilometraje` cuando el vehículo está encendido y la distancia ingresada es mayor a cero.

## Objetos creados en `main()`
Se instancian y prueban dos objetos de la clase `Automovil`:
1. `auto_1`: Toyota Corolla 2022, color Gris.
2. `auto_2`: Chevrolet Spark 2020, color Rojo.

## Cómo ejecutar el programa
Desde la raíz del repositorio o dentro de esta carpeta, ejecuta:

```bash
python "parcial 1 semana 2/automovil.py"
```
