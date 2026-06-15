class Mascota:
    def __init__(self, nombre, especie, edad):
        # Guardar los datos básicos de la mascota
        # Estos atributos describen a cada animal
        self.nombre  = nombre
        self.especie = especie
        self.edad    = edad

    def mostrar_informacion(self):
        # Mostrar los datos de la mascota en pantalla
        print("\n--- Información de la Mascota ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        # Diccionario que relaciona especies con su sonido
        sonidos = {"perro": "Guau!", "gato": "Miau!", "loro": "¡Habla loro!"}
        print(f"{self.nombre} dice: {sonidos.get(self.especie.lower(), 'Sin sonido registrado')}")
        