## Agenda de Contactos

## Descripción
Este sistema de gestión de contactos fue desarrollado en Visual Studio Code en lenguaje de programación Python. 
Esta aplicación permite agregar, editar, eliminar, buscar y visualizar contactos de forma simple mediante una interfaz de línea de comandos.

## Estructura del proyecto

- principal.py: archivo principal del proyecto
- README.md: documentación del proyecto
- Pruebas.md: informe de pruebas realizadas

# Características y funcionalidades que incluye
- **Agregar contactos**: Guarda nuevos contactos con nombre, teléfono, correo y dirección.
- **Buscar contactos**: Busca contactos por nombre o teléfono.
- **Editar contactos**: Modifica la información de un contacto existente.
- **Eliminar contactos**: Elimina contactos de la agenda.
- **Mostrar contactos**: Muestra todos los contactos guardados.

# Requisitos
- Python 3.6 o superior

## Uso
Ejecuta el programa principal:

python principal.py

Una vez iniciada la aplicación, se mostrará el siguiente menú:

```
--- AGENDA DE CONTACTOS ---
1. Agregar contacto
2. Buscar contacto
3. Editar contacto
4. Eliminar contacto
5. Mostrar contactos
6. Salir
```

### A continuacuón un ejemplo de cómo se debe ejecutar la aplicación

**Agregar un contacto:**
- Selecciona la opción 1
- Ingresa el nombre, teléfono, correo y dirección del nuevo contacto

**Buscar un contacto:**
- Selecciona la opción 2
- Ingresa el nombre o teléfono del contacto que quieres buscar

**Editar un contacto:**
- Selecciona la opción 3
- Ingresa el teléfono del contacto que quieres editar
- Proporciona los nuevos datos: nombre, correo y dirección

**Eliminar un contacto:**
- Selecciona la opción 4
- Ingresa el teléfono del contacto que quieres eliminar

## Estructura del código

### Clase `Contacto`
Representa un contacto individual con los siguientes atributos:
- `nombre`: Nombre del contacto
- `telefono`: Número de teléfono
- `correo`: Dirección de correo electrónico
- `direccion`: Dirección física

### Clase `AgendaContactos`
Gestiona la colección de contactos y proporciona métodos para:
- `agregar_contacto(contacto)`: Añade un nuevo contacto
- `buscar_contacto(dato)`: Busca contactos por nombre o teléfono
- `editar_contacto(telefono, nuevo_nombre, nuevo_correo, nueva_direccion)`: Actualiza los datos de un contacto
- `eliminar_contacto(telefono)`: Elimina un contacto
- `mostrar_contactos()`: Muestra todos los contactos

## Notas
- Los contactos se almacenan en memoria mientras se ejecuta el programa
- Al cerrar la aplicación, los datos no se guardan, como mejora se considerará a futuro implementar persistencia de datos.


