# Tarea Semana 4: Organización modular de un proyecto Python aplicando POO

**Estudiante:** John Vargas

## Descripción del sistema desarrollado

Se desarrolló un sistema básico de gestión de restaurante (`restaurante_app`) utilizando Programación Orientada a Objetos en Python. El sistema modela productos del menú (platos, bebidas y postres), clientes con sus pedidos y un servicio principal de restaurante que administra ambos elementos, aplicando constructores (`__init__()`), atributos, métodos, el método especial `__str__()` e importaciones entre módulos.

## Estructura del proyecto

```text
parcial 1 semana 4/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada módulo
- **`modelos/producto.py`**: Define la clase `Producto` con los atributos `nombre`, `categoria`, `precio` y `disponible`, además de `cambiar_disponibilidad()` y `__str__()`.
- **`modelos/cliente.py`**: Define la clase `Cliente` con los atributos `nombre`, `mesa`, `telefono` y `pedido`, e implementa `agregar_al_pedido()`, `calcular_total()`, `mostrar_pedido()` y `__str__()`.
- **`servicios/restaurante.py`**: Define la clase `Restaurante`, encargada de administrar el menú y los clientes registrados mediante `agregar_producto()`, `registrar_cliente()`, `asignar_producto_a_cliente()`, `mostrar_menu()`, `mostrar_clientes()` y `__str__()`.
- **`main.py`**: Punto de arranque del programa donde se instancian los objetos, se registran en el servicio y se muestra la información organizada en consola.

## Cómo ejecutar el programa

Desde la carpeta `parcial 1 semana 4`:

```bash
python restaurante_app/main.py
```

## Reflexión sobre la modularización y separación de responsabilidades

Organizar un proyecto en módulos y separar responsabilidades entre `modelos`, `servicios` y `main.py` permite mantener el código limpio, ordenado y fácil de entender. Al aislar las entidades del dominio (`Producto` y `Cliente`) de la lógica de gestión (`Restaurante`) y del punto de ejecución (`main.py`), cada archivo cumple una función única y bien definida; esto facilita localizar errores, reutilizar clases en otros contextos y escalar el sistema sin mezclar toda la lógica en un solo archivo.
