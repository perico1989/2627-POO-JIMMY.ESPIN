# Variables para almacenar la información de la mascota registrada.
nombre = ""
especie = ""
edad = 0


def registrar_mascota():
    """Solicita por teclado los datos de una mascota."""
    global nombre, especie, edad

    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")


def mostrar_informacion():
    """Muestra de forma organizada los datos registrados."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")
    print("----------------------------------")


if __name__ == "__main__":
    registrar_mascota()
    mostrar_informacion()
