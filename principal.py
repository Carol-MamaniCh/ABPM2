"""Sistema de Gestión de Contactos"""
"""Esta aplicación permite agregar, editar, eliminar y buscar contactos. 
También, permite mostrar los contactos guardados."""

# CLASE CONTACTO

class Contacto:
    def __init__(self, nombre, telefono, correo, direccion):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.direccion = direccion

    def __str__(self):
        return f"Nombre: {self.nombre} | Telefono: {self.telefono} | Correo: {self.correo} | Dirección: {self.direccion}"


# CLASE AGENDA DE CONTACTOS

class AgendaContactos:
    def __init__(self):
        self.contactos = []

    def agregar_contacto(self, contacto):
        self.contactos.append(contacto)

    def buscar_contacto(self, dato):
        resultados = []
        for c in self.contactos:
            if dato.lower() in c.nombre.lower() or dato in c.telefono:
                resultados.append(c)
        return resultados

    def editar_contacto(self, telefono, nuevo_nombre, nuevo_correo, nueva_direccion):
        for c in self.contactos:
            if c.telefono == telefono:
                c.nombre = nuevo_nombre
                c.correo = nuevo_correo
                c.direccion = nueva_direccion
                return True
        return False

    def eliminar_contacto(self, telefono):
        for c in self.contactos:
            if c.telefono == telefono:
                self.contactos.remove(c)
                return True
        return False

    def mostrar_contactos(self):
        if not self.contactos:
            print("No hay contactos.")
        for c in self.contactos:
            print(c)

# MENÚ

def menu():
    print("\n--- AGENDA DE CONTACTOS ---")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Editar contacto")
    print("4. Eliminar contacto")
    print("5. Mostrar contactos")
    print("6. Salir")

# PROGRAMA PRINCIPAL

agenda = AgendaContactos()

while True:
    menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")
        direccion = input("Dirección: ")
        contacto = Contacto(nombre, telefono, correo, direccion)
        agenda.agregar_contacto(contacto)
        print("El contacto ha sido agregado correctamente.")

    elif opcion == "2":
        dato = input("Buscar por nombre o teléfono: ")
        resultados = agenda.buscar_contacto(dato)
        if resultados:
            for r in resultados:
                print(r)
        else:
            print("No se encontraron contactos.")

    elif opcion == "3":
        telefono = input("Teléfono del contacto a editar: ")
        nombre = input("Nuevo nombre: ")
        correo = input("Nuevo correo: ")
        direccion = input("Nueva dirección: ")
        if agenda.editar_contacto(telefono, nombre, correo, direccion):
            print("El contacto fue actualizado.")
        else:
            print("El contacto no fue encontrado.")

    elif opcion == "4":
        telefono = input("Teléfono a eliminar: ")
        if agenda.eliminar_contacto(telefono):
            print("El contacto ha sido eliminado.")
        else:
            print("El contacto no fue encontrado.")

    elif opcion == "5":
        agenda.mostrar_contactos()

    elif opcion == "6":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida. Ingrese un número del 1 al 6.")
