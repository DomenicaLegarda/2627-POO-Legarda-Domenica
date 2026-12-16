# Clase: Mascota

class Mascota:
    # Constructor: Inicializa los atributos de la mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método: Mostrar información completa de la mascota
    def mostrar_informacion(self):
        print("-------------------------------")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")
        print("-------------------------------")

    # Método: Hacer sonido según la especie de la mascota
    def hacer_sonido(self):
        especie_minuscula = self.especie.lower()
        if especie_minuscula == "perro":
            print(f"{self.nombre} dice: ¡Guau Guau!")
        elif especie_minuscula == "loro":
            print(f"{self.nombre} dice: ¡Hola! ¡Soy un loro!")
        elif especie_minuscula == "vaca":
            print(f"{self.nombre} dice: ¡Muuuuu!")
        elif especie_minuscula == "gato":
            print(f"{self.nombre} dice: ¡Miau Miau!")
        else:
            print(f"{self.nombre} emite un sonido característico.")
        print()