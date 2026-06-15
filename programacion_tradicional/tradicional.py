def registrar_mascota():
    # Solicita los datos de la mascota al usuario
    # Esta función devuelve un diccionario con la información capturada
    nombre  = input("Nombre de la mascota: ")
    especie = input("Raza: ")
    edad    = int(input("Edad (años): "))
    return {"nombre": nombre, "raza": especie, "edad": edad}

def mostrar_informacion(mascota):
    # Imprime la información recopilada en formato claro
    print("\n--- Información de la Mascota ---")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Raza   : {mascota['raza']}")
    print(f"Edad   : {mascota['edad']} año(s)")

# Ejecuta el proceso principal
mascota = registrar_mascota()
mostrar_informacion(mascota)
