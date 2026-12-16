from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        self._productos = []
        self._clientes = []

    def agregar_producto(self, producto):
        self._productos.append(producto)

    def agregar_cliente(self, cliente):
        self._clientes.append(cliente)

    def mostrar_menu(self):
        print(f"\nMenú de {self.nombre}")
        print("-" * 40)
        if not self._productos:
            print("No hay productos registrados.")
            return
        for numero, producto in enumerate(self._productos, start=1):
            print(f"{numero}. {producto}")

    def mostrar_clientes(self):
        print(f"\nClientes registrados en {self.nombre}")
        print("-" * 40)
        if not self._clientes:
            print("No hay clientes registrados.")
            return
        for numero, cliente in enumerate(self._clientes, start=1):
            print(f"{numero}. {cliente}")

    def __str__(self):
        return (
            f"Restaurante: {self.nombre} | "
            f"Productos: {len(self._productos)} | "
            f"Clientes: {len(self._clientes)}"
        )
