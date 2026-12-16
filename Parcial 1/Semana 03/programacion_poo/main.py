# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

# Bloque principal del programa: se ejecuta al correr este archivo
if __name__ == "__main__":
    # Mensaje de bienvenida al sistema
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")
    
    # Creamos cuatro objetos (instancias) de la clase Mascota
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota2 = Mascota("Pipo", "Loro", 8)
    mascota3 = Mascota("Lola", "Vaca", 5)
    mascota4 = Mascota("Copo", "Gato", 7)
    
    # Mostramos los datos y el sonido de la primera mascota
    print("--- Mascota 1 ---")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    # Mostramos los datos y el sonido de la segunda mascota
    print("\n--- Mascota 2 ---")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    
    # Mostramos los datos y el sonido de la tercera mascota
    print("\n--- Mascota 3 ---")
    mascota3.mostrar_informacion()
    mascota3.hacer_sonido()
    
    # Mostramos los datos y el sonido de la cuarta mascota
    print("\n--- Mascota 4 ---")
    mascota4.mostrar_informacion()
    mascota4.hacer_sonido()