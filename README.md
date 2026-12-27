# Tarea Semana 4 – Sistema de Gestión de Restaurante

**Estudiante:** Neycer Pérez  
**Asignatura:** Programación Orientada a Objetos

## Descripción
Proyecto académico desarrollado en Python para aplicar programación orientada a objetos mediante un sistema modular de gestión de restaurante. Permite registrar productos y clientes, procesar pedidos, consultar el catálogo y revisar el historial de compras.

## Estructura del proyecto
```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
README.md
.gitignore
```

## Responsabilidad de los módulos
- **modelos/producto.py:** define la clase `Producto`, sus atributos y operaciones de disponibilidad e inventario.
- **modelos/cliente.py:** define la clase `Cliente` y administra su historial de pedidos.
- **servicios/restaurante.py:** define la clase `Restaurante`, que registra productos y clientes y procesa pedidos.
- **main.py:** crea los objetos, importa las clases y ejecuta una demostración del sistema.

## Conceptos de POO aplicados
- Clases y objetos.
- Constructores mediante `__init__()`.
- Atributos y métodos.
- Método especial `__str__()`.
- Separación de responsabilidades e importación entre módulos.

## Requisitos y ejecución
Se requiere Python 3. Desde la carpeta del proyecto, ejecutar:
```bash
python main.py
```

## Reflexión
La modularización organiza el código según la responsabilidad de cada clase. Separar los modelos del servicio principal facilita la lectura, las pruebas, el mantenimiento y la ampliación del programa. Las importaciones permiten reutilizar las clases sin concentrar toda la lógica en un único archivo.
