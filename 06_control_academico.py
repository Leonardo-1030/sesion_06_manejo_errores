"""
Sistema de registro de calificaciones con validaciones.

Sesión 06 - Manejo de errores
Permite registrar estudiantes, mostrarlos, consultar el promedio general
y buscar un estudiante por nombre.
"""


def pedir_nombre(estudiantes):
    """Solicita un nombre y valida que no esté vacío ni duplicado.

    Parámetros:
        estudiantes (list): lista de diccionarios con los estudiantes ya registrados.

    Retorna:
        str: el nombre válido, o None si la validación falla.
    """
    nombre = input("Nombre: ").strip()

    if nombre == "":
        print("Error: el nombre no puede estar vacío.")
        return None

    for est in estudiantes:
        if est.get("nombre", "").lower() == nombre.lower():
            print(f"Error: el estudiante '{nombre}' ya está registrado.")
            return None

    return nombre


def pedir_edad():
    """Solicita la edad y valida que sea un entero mayor a 0.

    Retorna:
        int: la edad válida, o None si la validación falla.
    """
    try:
        edad = int(input("Edad: ").strip())
    except ValueError:
        print("Error: la edad debe ser un número entero.")
        return None

    if edad <= 0:
        print("Error: la edad debe ser mayor a 0.")
        return None

    return edad


def pedir_calificacion():
    """Solicita la calificación y valida que sea numérica entre 0 y 100.

    Retorna:
        float: la calificación válida, o None si la validación falla.
    """
    try:
        calificacion = float(input("Calificación (0-100): ").strip())
    except ValueError:
        print("Error: la calificación debe ser un valor numérico.")
        return None

    if calificacion < 0 or calificacion > 100:
        print("Error: la calificación debe estar entre 0 y 100.")
        return None

    return calificacion


def registrar_estudiante(estudiantes):
    """Registra un nuevo estudiante en la lista si todos los datos son válidos.

    Parámetros:
        estudiantes (list): lista de diccionarios donde se guarda el registro.
    """
    nombre = pedir_nombre(estudiantes)
    if nombre is None:
        return

    edad = pedir_edad()
    if edad is None:
        return

    calificacion = pedir_calificacion()
    if calificacion is None:
        return

    estudiantes.append({
        "nombre": nombre,
        "edad": edad,
        "calificacion": calificacion,
    })
    print(f"Estudiante '{nombre}' registrado correctamente.")


def mostrar_estudiantes(estudiantes):
    """Muestra todos los estudiantes registrados.

    Parámetros:
        estudiantes (list): lista de diccionarios con los estudiantes.
    """
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return

    print("\n--- Lista de estudiantes ---")
    for i, est in enumerate(estudiantes, start=1):
        print(f"{i}. {est.get('nombre')} | Edad: {est.get('edad')} | "
              f"Calificación: {est.get('calificacion')}")


def calcular_promedio(estudiantes):
    """Calcula el promedio general de las calificaciones.

    Parámetros:
        estudiantes (list): lista de diccionarios con los estudiantes.

    Retorna:
        float: el promedio, o None si no hay estudiantes.
    """
    if len(estudiantes) == 0:
        return None

    total = 0
    for est in estudiantes:
        total += est.get("calificacion", 0)

    return total / len(estudiantes)


def consultar_promedio(estudiantes):
    """Muestra el promedio general o informa si no hay registros.

    Parámetros:
        estudiantes (list): lista de diccionarios con los estudiantes.
    """
    promedio = calcular_promedio(estudiantes)

    if promedio is None:
        print("No hay estudiantes registrados para calcular el promedio.")
    else:
        print(f"Promedio general: {promedio:.2f}")


def buscar_estudiante(estudiantes):
    """Busca un estudiante por nombre sin distinguir mayúsculas/minúsculas.

    Parámetros:
        estudiantes (list): lista de diccionarios con los estudiantes.
    """
    nombre = input("Nombre a buscar: ").strip().lower()

    for est in estudiantes:
        if est.get("nombre", "").lower() == nombre:
            print(f"Encontrado: {est.get('nombre')} | Edad: {est.get('edad')} | "
                  f"Calificación: {est.get('calificacion')}")
            return

    print("El estudiante no existe.")


def mostrar_menu():
    """Imprime el menú principal."""
    print("\n===== CONTROL ACADÉMICO =====")
    print("1. Registrar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Consultar promedio general")
    print("4. Buscar estudiante")
    print("5. Salir")


def main():
    """Función principal: ejecuta el menú dentro de un ciclo while."""
    estudiantes = []
    opcion = ""

    while opcion != "5":
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            mostrar_estudiantes(estudiantes)
        elif opcion == "3":
            consultar_promedio(estudiantes)
        elif opcion == "4":
            buscar_estudiante(estudiantes)
        elif opcion == "5":
            print("Programa finalizado. ¡Hasta pronto!")
        else:
            print("Opción inválida. Elija un número del 1 al 5.")


if __name__ == "__main__":
    main()
