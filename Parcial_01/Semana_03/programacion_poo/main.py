from mascota import Mascota


def main():
    # Cada objeto mantiene sus propios atributos.
    mascota_1 = Mascota("Luna", "Gato", 3)
    mascota_2 = Mascota("Max", "Perro", 5)

    # Se invocan los métodos para mostrar y usar el comportamiento de cada objeto.
    for mascota in (mascota_1, mascota_2):
        print("\n--- Información de la mascota ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
