from datetime import date


class Mascota:
    def __init__(self, nombre, genero, fecha_de_nacimiento, color):
        self.nombre = nombre
        self.genero = genero
        self.fecha_de_nacimiento = fecha_de_nacimiento
        self.color = color

    def calcular_edad(self):
        hoy = date.today()
        edad = hoy.year - self.fecha_de_nacimiento.year
        if (hoy.month, hoy.day) < (
            self.fecha_de_nacimiento.month,
            self.fecha_de_nacimiento.day,
        ):
            edad -= 1
        return edad

    def describir(self):
        return (
            f"{self.nombre} es un perro de género {self.genero}, "
            f"tiene {self.calcular_edad()} años y su color es {self.color}."
        )


if __name__ == "__main__":
    mascota_uno = Mascota("Max", "masculino", date(2025, 5, 3), "marrón")
    mascota_dos = Mascota("Luna", "femenino", date(2024, 4, 2), "blanco")

    print(mascota_uno.describir())
    print(mascota_dos.describir())
