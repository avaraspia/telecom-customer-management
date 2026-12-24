import pymongo

# Leer string 
with open("connection.txt", "r") as f:
    uri = f.read().strip()

# Conectar MongoDB
client = pymongo.MongoClient(uri)
db = client["telecom_db"]
clientes_collection = db["clientes"]

print(" Conexión exitosa a la base de datos 'telecom_db'")

# Funciones
def mostrar_todos_clientes():
    print("\n=== Todos los clientes ===")
    clientes = clientes_collection.find()
    for cliente in clientes:
        print(cliente)

def agregar_cliente():
    rut = input("RUT: ")
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    direccion = input("Dirección: ")
    plan = input("Plan: ")
    vencimiento_contrato = input("Vencimiento del contrato (AAAA-MM-DD): ")
    fecha_pago = input("Fecha de pago (AAAA-MM-DD): ")
    estado = "Activo"

    cliente = {
        "rut": rut,
        "nombre": nombre,
        "edad": edad,
        "direccion": direccion,
        "plan": plan,
        "vencimiento_contrato": vencimiento_contrato,
        "fecha_pago": fecha_pago,
        "estado": estado
    }

    clientes_collection.insert_one(cliente)
    print(f"Cliente {nombre} agregado correctamente.")
def buscar_cliente_rut():
    print("\n=== Buscar cliente por RUT ===")
    rut = input("Ingrese el RUT del cliente: ")
    cliente = clientes_collection.find_one({"rut": rut, "estado": "Activo"})
    if cliente:
        print(cliente)
    else:
        print(" Cliente no encontrado o está inactivo.")

def mostrar_clientes_por_plan():
    print("\n=== Mostrar clientes por plan ===")
    plan = input("Ingrese el nombre del plan: ")
    clientes = clientes_collection.find({"plan": plan, "estado": 
"Activo"})
    found = False
    for cliente in clientes:
        print(cliente)
        found = True
    if not found:
        print(" No hay clientes activos con ese plan.")

def pasar_cliente_inactivo():
    print("\n=== Pasar cliente a inactivo ===")
    rut = input("Ingrese el RUT del cliente: ")
    cliente = clientes_collection.find_one({"rut": rut, "estado": 
"Activo"})
    if cliente:
        clientes_collection.update_one(
            {"rut": rut},
            {"$set": {"estado": "Inactivo", "direccion": "", "fecha_pago": ""}}
        )
        print(f" Cliente {cliente['nombre']} ahora está inactivo.")
    else:
        print(" Cliente no encontrado o ya está inactivo.")

# Menú principal
def menu():
    while True:
        print("\n=== Menú de Gestión de Clientes ===")
        print("1. Mostrar todos los clientes")
        print("2. Buscar cliente por RUT")
        print("3. Mostrar clientes por plan")
        print("4. Agregar nuevo cliente")
        print("5. Pasar cliente a inactivo")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_todos_clientes()
        elif opcion == "2":
            buscar_cliente_rut()
        elif opcion == "3":
            mostrar_clientes_por_plan()
        elif opcion == "4":
            agregar_cliente()
        elif opcion == "5":
            pasar_cliente_inactivo()
        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida, intente nuevamente.")

# Ejecutar menú
menu()

