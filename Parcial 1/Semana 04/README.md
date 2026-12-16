# Sistema de Gestión de Restaurante

## Datos del estudiante
**Nombre:** Legarda Mendoza Domenica Stefany

## Descripción del sistema
El presente proyecto desarrolla un sistema básico para la gestión de un restaurante, implementado en Python utilizando los principios de la Programación Orientada a Objetos. El propósito principal es demostrar la correcta organización modular del código, dividiendo el proyecto en modelos, servicios y el archivo principal de ejecución.

Mediante este sistema se pueden registrar los diferentes platos y bebidas que conforman el menú, registrar los datos de cada cliente, y visualizar toda la información de forma ordenada en la consola.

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
Organizar un proyecto en módulos es muy importante porque permite separar las responsabilidades de cada parte del código, ya que esto facilita la lectura, la corrección de errores y el mantenimiento, ya que se puede modificar una sección sin afectar a las demás, y es una buena práctica esencial en el desarrollo de software.
