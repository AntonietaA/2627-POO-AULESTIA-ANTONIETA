class Mascota:
    def __init__(self, nombre, genero, edad, color):
        self.nombre = nombre
        self.genero = genero
        self.edad = edad
        self.color = color

    def cumplir_anios(self):
        self.edad += 1
        return f"{self.nombre} ahora tiene {self.edad} años."

    def describir(self):
        return (
            f"{self.nombre} es un perro de género {self.genero}, "
            f"tiene {self.edad} años y su color es {self.color}."
        )


if __name__ == "__main__":
    mascota_uno = Mascota("Max", "masculino", 3, "marrón")
    mascota_dos = Mascota("Luna", "femenino", 2, "blanco")

    print(mascota_uno.describir())
    print(mascota_dos.describir())
    print(mascota_uno.cumplir_anios())
