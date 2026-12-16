# Función para pedir al usuario los datos de una mascota
def registrar_mascota():
    # Solicitamos cada dato por teclado
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota: ")
    # Devolvemos los tres valores ingresados
    return nombre, especie, edad

# Función que muestra en pantalla la información de una mascota
def mostrar_información(nombre, especie, edad):
    print("\n--- Información de la Mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")
    print("----------------------------------")

# Bloque principal del programa: se ejecuta cuando corremos este archivo directamente
if __name__ == "__main__":
    print("=== Sistema de Gestión de Mascotas ===")
    
    # Bucle para pedir una cantidad válida de mascotas
    while True:
        try:
            # Intentamos convertir la entrada a número entero
            cantidad = int(input("\n¿Cuántas mascotas desea registrar? "))
            break  # Si no hay error, salimos del bucle
        except ValueError:
            # Si el usuario escribe algo que no es un número, mostramos un mensaje de error
            print("Por favor, ingresa un número válido.")
    
    # Repetimos el proceso según la cantidad indicada
    for i in range(cantidad):
        print(f"\nMascota {i + 1}")  # Mostramos el número de mascota
        nombre, especie, edad = registrar_mascota()  # Pedimos los datos
        mostrar_información(nombre, especie, edad)   # Mostramos los datos ingresados