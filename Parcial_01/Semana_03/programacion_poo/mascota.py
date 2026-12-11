class Mascota:
    """Representa una mascota con sus datos y comportamientos básicos."""

    def __init__(self, nombre, especie, edad):
        # Los atributos guardan el estado propio de cada mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Presenta los datos de esta mascota."""
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Describe el comportamiento de sonido de la mascota."""
        print(f"{self.nombre} ({self.especie}) hace un sonido.")
