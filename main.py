# Importamos funciones del archivo login.py
from login import file_login, authenticate

# Importamos todas las funciones del CRUD (create, read, update, delete)
from crud import *


# ==============================
#   MENÚ PRINCIPAL DEL SISTEMA
# ==============================
def menu_loop():
    # Bucle infinito para mantener el menú abierto hasta que el usuario elija salir
    while True:
        print("===> Menu <===")
        print("1) Crear usuario")
        print("2) Listar usuario")
        print("3) Buscar usuario")
        print("4) Actualizar usuario por correo")
        print("5) Eliminar usuario")
        print("6) Salir")

        # Pedimos opción al usuario
        option = input("Elije una opcion: ")

        # Validamos que la opción sea un número
        if not option.isdigit():
            print("Solo se permiten numeros...")
            continue  # vuelve a pedir opción

        # Convertimos la opción a entero
        option = int(option)

        # Estructura match-case para ejecutar la opción seleccionada
        match option:
            case 1:
                create_user()            # Crear
            case 2:
                list_users()             # Listar
            case 3:
                search_user_by_email()   # Buscar
            case 4:
                update_user()            # Actualizar
            case 5:
                delete_user()            # Eliminar
            case 6:
                print("Cerrando sistema...")
                break                     # Sale del bucle y termina
            case _:
                print("Opcion no valida")


# ==============================
#        FUNCIÓN PRINCIPAL
# ==============================
def main():
    # Crea los archivos CSV si no existen
    file_login()

    print("===> Bienvenido a tu registros de usuarios <===")
    print("Porfavor inicia sesion:")

    # Si authenticate() devuelve False → sale del sistema
    if not authenticate():
        return

    try:
        # Llamamos al menú si logró iniciar sesión
        menu_loop()

    except KeyboardInterrupt:
        # Si el usuario presiona CTRL + C, no explota el programa
        print("Interrupcion... saliendo")


# ==============================
#   EJECUCIÓN PRINCIPAL
# ==============================
if __name__ == "__main__":
    main()
