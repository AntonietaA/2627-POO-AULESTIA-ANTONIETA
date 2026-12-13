# =====================================================
# Programación Tradicional
# Sistema básico de registro de mascotas
# =====================================================

from datetime import date


def calcular_edad(fecha_nacimiento):
    # Calcula la edad a partir de la fecha de nacimiento.
    hoy = date.today()
    edad = hoy.year - fecha_nacimiento.year
    if (hoy.month, hoy.day) < (
        fecha_nacimiento.month,
        fecha_nacimiento.day,
    ):
        edad -= 1
    return edad


def registrar_mascota():
    # Solicita los datos de una mascota mediante teclado.
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        fecha_texto = input(
            "Ingrese la fecha de nacimiento (AAAA-MM-DD): "
        ).strip()
        try:
            fecha_nacimiento = date.fromisoformat(fecha_texto)
            if fecha_nacimiento > date.today():
                print("La fecha de nacimiento no puede ser futura.")
                continue
            break
        except ValueError:
            print("Ingrese una fecha válida con el formato AAAA-MM-DD.")

    edad = calcular_edad(fecha_nacimiento)
    return nombre, especie, fecha_nacimiento, edad


def mostrar_mascota(nombre, especie, fecha_nacimiento, edad):
    # Muestra la información registrada de una mascota.
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre             : {nombre}")
    print(f"Especie            : {especie}")
    print(f"Fecha nacimiento   : {fecha_nacimiento.strftime('%d/%m/%Y')}")
    print(f"Edad               : {edad} años")


# =====================================================
# Programa principal
# =====================================================

if __name__ == "__main__":
    datos_mascota = registrar_mascota()
    mostrar_mascota(*datos_mascota)
