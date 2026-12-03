class Celular:
    def __init__(self, marca, modelo, almacenamiento):
        self.marca = marca
        self.modelo = modelo
        self.almacenamiento = almacenamiento

    def mostrar_especificaciones(self):
        return f"Marca: {self.marca}, Modelo: {self.modelo}, Almacenamiento: {self.almacenamiento} GB"

    def verificar_espacio(self, uso):
        disponible = self.almacenamiento - uso
        return f"Espacio usado: {uso} GB, Espacio disponible: {disponible} GB"


celular1 = Celular("Samsung", "Galaxy S23", 128)
celular2 = Celular("Xiaomi", "Redmi Note 12", 64)

print(celular1.mostrar_especificaciones())
print(celular1.verificar_espacio(45))
print()
print(celular2.mostrar_especificaciones())
print(celular2.verificar_espacio(28))
