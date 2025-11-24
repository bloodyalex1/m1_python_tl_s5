import csv

# Archivo de usuarios
user_file = "users.csv"


# ==========================================
#       CARGAR USUARIOS DESDE CSV
# ==========================================
def load_users():
    users = []

    try:
        with open(user_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                users.append(row)    # Agregamos cada usuario al listado

    except:
        pass  # Si está vacío, no explota

    return users


# ==========================================
#     GUARDAR USUARIOS EN users.csv
# ==========================================
def save_users(users):
    with open(user_file, "w", newline="", encoding="utf-8") as f:
        fields = ["nombre", "apellido", "correo"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(users)  # Guarda todo el listado


# ==========================================
#              CREAR USUARIO
# ==========================================
def create_user():
    users = load_users()

    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    correo = input("Correo: ").strip()

    users.append({
        "nombre": nombre,
        "apellido": apellido,
        "correo": correo
    })

    save_users(users)
    print("Usuario creado con éxito ✔")


# ==========================================
#              LISTAR USUARIOS
# ==========================================
def list_users():
    users = load_users()

    if not users:
        print("No hay usuarios registrados.")
        return

    print("\n=== LISTA DE USUARIOS ===")
    for i, u in enumerate(users, 1):
        print(f"{i}) {u['nombre']} {u['apellido']} - {u['correo']}")
    print("=========================\n")


# ==========================================
#          BUSCAR USUARIO POR CORREO
# ==========================================
def search_user_by_email():
    email = input("Correo a buscar: ").strip()
    users = load_users()

    for u in users:
        if u["correo"] == email:
            print(f"Usuario encontrado: {u['nombre']} {u['apellido']}")
            return u

    print("Usuario no encontrado.")
    return None


# ==========================================
#             ACTUALIZAR USUARIO
# ==========================================
def update_user():
    users = load_users()
    email = input("Correo del usuario a actualizar: ").strip()

    for u in users:
        if u["correo"] == email:
            print("Dejar en blanco para no cambiar el dato")
            new_name = input("Nuevo nombre: ")
            new_last = input("Nuevo apellido: ")

            if new_name:
                u["nombre"] = new_name

            if new_last:
                u["apellido"] = new_last

            save_users(users)
            print("Usuario actualizado ✔")
            return

    print("Usuario no encontrado.")


# ==========================================
#             ELIMINAR USUARIO
# ==========================================
def delete_user():
    users = load_users()
    email = input("Correo del usuario a eliminar: ").strip()

    for u in users:
        if u["correo"] == email:
            users.remove(u)
            save_users(users)
            print("Usuario eliminado ✔")
            return

    print("Usuario no encontrado.")
