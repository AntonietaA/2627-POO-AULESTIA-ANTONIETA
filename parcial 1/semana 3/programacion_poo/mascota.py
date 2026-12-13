# =====================================================
# Clase Mascota
# =====================================================

from datetime import date


class Mascota:
    # Representa una mascota mediante atributos y métodos.

    def __init__(self, nombre, especie, fecha_nacimiento):
        self.nombre = nombre
        self.especie = especie
        self.fecha_nacimiento = fecha_nacimiento
        self.edad = self.calcular_edad()

    def calcular_edad(self):
        # Calcula la edad actual de la mascota.
        hoy = date.today()
        edad = hoy.year - self.fecha_nacimiento.year
        if (hoy.month, hoy.day) < (
            self.fecha_nacimiento.month,
            self.fecha_nacimiento.day,
        ):
            edad -= 1
        return edad

    def mostrar_informacion(self):
        # Muestra la información almacenada en el objeto.
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre             : {self.nombre}")
        print(f"Especie            : {self.especie}")
        print(f"Fecha nacimiento   : {self.fecha_nacimiento.strftime('%d/%m/%Y')}")
        print(f"Edad               : {self.edad} años")

    def hacer_sonido(self):
        # Retorna un sonido según la especie de la mascota.
        sonidos = {
            "perro": "¡Guau!",
            "gato": "¡Miau!",
            "ave": "¡Pío!",
            "conejo": "¡Haciendo sonidos suaves!",
        }
        return sonidos.get(self.especie.lower(), "¡Esta mascota hace un sonido propio!")
