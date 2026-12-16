# Sistema de Gestión de Restaurante

## Datos del estudiante
Nombre completo: 
Asignatura: Programación Orientada a Objetos
Semana: 4

## Descripción del sistema
Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python aplicando la Programación Orientada a Objetos. El objetivo es organizar el código de forma modular, separando los modelos, los servicios y el archivo principal de ejecución.

El sistema permite registrar productos para el menú, indicar si están disponibles o agotados, registrar clientes y mostrar toda la información en consola.

## Estructura del proyecto

restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
├── main.py
└── README.md

## Explicación de cada módulo
- **modelos**: Contiene las clases que representan las entidades del sistema. La clase `Producto` representa cada plato o bebida con sus atributos, y la clase `Cliente` representa a cada persona registrada.
- **servicios**: Contiene la clase `Restaurante`, que administra los productos y clientes registrados, además de mostrar el menú y la lista de clientes.
- **main.py**: Es el archivo principal de ejecución, donde se crean los objetos, se registran los datos y se muestran los resultados por consola.

## Reflexión sobre la organización modular
Organizar un proyecto en módulos es muy importante porque permite separar las responsabilidades de cada parte del código. Esto facilita la lectura, la corrección de errores y el mantenimiento, ya que se puede modificar una sección sin afectar a las demás. Es una buena práctica esencial en el desarrollo de software.