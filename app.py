## 🐍 Código: `gestor_clientes.py`
import csv
import json

# -------------------------------
# Funciones auxiliares
# -------------------------------

def cargar_clientes_csv():
    clientes = []
    try:
        with open("clientes.csv", mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                clientes.append(fila)
    except FileNotFoundError:
        pass
    return clientes

def guardar_clientes_csv(clientes):
    with open("clientes.csv", mode="w", newline="", encoding="utf-8") as archivo:
        campos = ["id", "nombre", "correo", "telefono"]
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(clientes)

def guardar_clientes_json(clientes):
    with open("clientes.json", mode="w", encoding="utf-8") as archivo:
        json.dump(clientes, archivo, indent=4, ensure_ascii=False)

# -------------------------------
# Funciones CRUD
# -------------------------------

def registrar_cliente(clientes):
    id_cli = input("Ingrese ID del cliente: ")
    nombre = input("Ingrese nombre: ")
    correo = input("Ingrese correo: ")
    telefono = input("Ingrese teléfono: ")

    cliente = {"id": id_cli, "nombre": nombre, "correo": correo, "telefono": telefono}
    clientes.append(cliente)
    print("✅ Cliente registrado con éxito.")

def consultar_cliente(clientes):
    id_cli = input("Ingrese ID a consultar: ")
    for cli in clientes:
        if cli["id"] == id_cli:
            print(f"📌 Cliente encontrado: {cli}")
            return
    print("⚠️ Cliente no encontrado.")

def modificar_cliente(clientes):
    id_cli = input("Ingrese ID a modificar: ")
    for cli in clientes:
        if cli["id"] == id_cli:
            cli["nombre"] = input("Nuevo nombre: ")
            cli["correo"] = input("Nuevo correo: ")
            cli["telefono"] = input("Nuevo teléfono: ")
            print("✅ Cliente modificado con éxito.")
            return
    print("⚠️ Cliente no encontrado.")

def eliminar_cliente(clientes):
    id_cli = input("Ingrese ID a eliminar: ")
    for cli in clientes:
        if cli["id"] == id_cli:
            clientes.remove(cli)
            print("🗑️ Cliente eliminado con éxito.")
            return
    print("⚠️ Cliente no encontrado.")

# -------------------------------
# Menú principal
# -------------------------------

def menu():
    clientes = cargar_clientes_csv()

    while True:
        print("\n--- Gestor de Clientes ---")
        print("1. Registrar cliente")
        print("2. Consultar cliente")
        print("3. Modificar cliente")
        print("4. Eliminar cliente")
        print("5. Guardar y salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_cliente(clientes)
        elif opcion == "2":
            consultar_cliente(clientes)
        elif opcion == "3":
            modificar_cliente(clientes)
        elif opcion == "4":
            eliminar_cliente(clientes)
        elif opcion == "5":
            guardar_clientes_csv(clientes)
            guardar_clientes_json(clientes)
            print("💾 Datos guardados en CSV y JSON. ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu()
