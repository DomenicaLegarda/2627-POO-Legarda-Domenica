from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# 1. Crear el restaurante
mi_restaurante = Restaurante("El Fogón Casero")

# 2. Registrar 5 productos en el menú
mi_restaurante.agregar_producto(Producto("Encebollado", "Plato Fuerte", 6.50))
mi_restaurante.agregar_producto(Producto("Llapingachos con huevo", "Plato Fuerte", 5.00))
mi_restaurante.agregar_producto(Producto("Seco de Chivo", "Plato Fuerte", 8.50))
mi_restaurante.agregar_producto(Producto("Jugo de Maracuyá", "Bebida", 1.80))
mi_restaurante.agregar_producto(Producto("Helado de vainilla", "Postre", 2.50, disponible=False))

# 3. Registrar clientes
cliente1 = Cliente("Ana Vásquez", "1712345678", "0987654321", 3)
cliente2 = Cliente("Luis Tapia", "1898765432", "0991234567", 5)
cliente3 = Cliente("María Rodríguez", "1912345670", "0995554433", 2)

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)
mi_restaurante.agregar_cliente(cliente3)

# 4. Mostrar toda la información del sistema
print("=" * 55)
print("      SISTEMA DE GESTIÓN DE RESTAURANTE - POO      ")
print("=" * 55)
print(mi_restaurante)

mi_restaurante.mostrar_menu()
mi_restaurante.mostrar_clientes()
