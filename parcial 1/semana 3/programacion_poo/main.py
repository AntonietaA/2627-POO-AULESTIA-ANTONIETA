
# Programa principal
# Gestión de mascotas usando POO

from datetime import date

from mascota import Mascota


# Crear objetos
if __name__ == "__main__":
    mascota_uno = Mascota("Max", "Perro", date(2023, 5, 10))
    mascota_dos = Mascota("Luna", "Gato", date(2024, 8, 15))
    mascota_tres = Mascota("Hamtaro", "cuy", date(2022, 3, 5))

    # Mostrar información y ejecutar métodos
    mascota_uno.mostrar_informacion()
    print(f"Sonido: {mascota_uno.hacer_sonido()}")

    mascota_dos.mostrar_informacion()
    print(f"Sonido: {mascota_dos.hacer_sonido()}")

    mascota_tres.mostrar_informacion()
    print(f"Sonido: {mascota_tres.hacer_sonido()}")
