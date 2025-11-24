import csv
import os
import sys
import getpass
from typing import *

# Archivos que usará el sistema
loging_file = "login.csv"     # Archivo de credenciales
user_file = "users.csv"       # Archivo de usuarios


# ==========================================
#  CREA login.csv y users.csv si no existen
# ==========================================
def file_login():

    # --- Crear login.csv ---
    if not os.path.exists(loging_file):
        try:
            with open(loging_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["correo", "password"])     # cabeceras
                writer.writerow(["admin123@gmail.com", "admin123@"])  # credencial por defecto
            print(f"Se creó {loging_file} con credencial por defecto.")
        except Exception as e:
            print("Error al crear login.csv:", e)
            sys.exit(1)  # Cierra el sistema si no puede crear el archivo

    # --- Crear users.csv ---
    if not os.path.exists(user_file):
        try:
            with open(user_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["nombre", "apellido", "correo"])
            print(f"Se creó {user_file} vacío.")
        except Exception as e:
            print("Error al crear users.csv:", e)
            sys.exit(1)


# ==========================================
#  CARGA las credenciales desde login.csv
# ==========================================
def load_logins() -> List[Dict[str, str]]:
    logins = []

    try:
        with open(loging_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # strip() quita espacios
                logins.append({
                    "correo": row["correo"].strip(),
                    "password": row["password"].strip()
                })
    except:
        print("Error leyendo login.csv")

    return logins


# ==========================================
#          AUTENTICACIÓN DEL USUARIO
# ==========================================
def authenticate(max_attempts: int = 3) -> bool:
    logins = load_logins()  # Cargar las credenciales almacenadas

    if not logins:
        print("No hay credenciales disponibles.")
        return False

    attempts = 0

    while attempts < max_attempts:

        email = input("Correo: ").strip()

        # getpass oculta la contraseña en consola
        try:
            password = getpass.getpass("Contraseña: ")
        except:
            password = input("Contraseña: ")

        # Verificar si el correo y contraseña coinciden
        found = any(
            l["correo"].lower() == email.lower() and
            l["password"] == password
            for l in logins
        )

        if found:
            print("Inicio de sesión exitoso ✔")
            return True

        else:
            attempts += 1
            print(f"Credenciales incorrectas ({attempts}/{max_attempts})")

    print("Muchos intentos, sistema cerrado.")
    return False
