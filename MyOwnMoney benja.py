# --- SISTEMA BANCO MYOWNMONEY ---
# Import de la libreria datetime
from datetime import datetime

# Definición de Constantes
BANCO_NOMBRE = "Banco MyOwnMoney"

# Funciones Auxiliares
def pedir_texto(mensaje):
    """Solicita un texto y valida que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Error: Este campo no puede estar vacío. Intente nuevamente.")

def pedir_fecha(mensaje):
    """Valida que la fecha tenga formato DD/MM/AAAA y exista en el calendario."""
    while True:
        fecha_str = input(mensaje).strip()
        try:
            datetime.strptime(fecha_str, "%d/%m/%Y")
            return fecha_str
        except ValueError:
            print("Error: Fecha inválida. Use el formato DD/MM/AAAA (ej. 29/11/2026).")

def pedir_monto_positivo(mensaje):
    """Solicita un monto numérico entero mayor a 0 usando try-except."""
    while True:
        try:
            monto = int(input(mensaje))
            if monto > 0:
                return monto
            print("Error: El monto debe ser mayor a 0.")
        except ValueError:
            print("Error: Debe ingresar un valor numérico entero válido.")

def pedir_tipo_movimiento():
    """Restringe el tipo de movimiento solo a 'ingreso' o 'giro'."""
    while True:
        tipo = input("Ingrese tipo de movimiento (ingreso / giro): ").strip().lower()
        if tipo in ("ingreso", "giro"):
            return tipo.capitalize()
        print("Error: Debe escribir 'ingreso' o 'giro'.")

# Funciones de los módulos del sistema

def mostrar_menu():
    """Muestra las opciones del menú principal."""
    print("\n" + "=" * 45)
    print(f"   MENÚ PRINCIPAL - {BANCO_NOMBRE.upper()}")
    print("=" * 45)
    print("1. Ingreso de Clientes")
    print("2. Ingreso de Movimientos")
    print("3. Ingreso de Transferencias Electrónicas (TEF)")
    print("4. Ingreso de Pagos Digitales")
    print("5. Ingreso de Reclamos")
    print("6. Consultar Registros")
    print("7. Salir")
    print("=" * 45)

def ingresar_cliente(clientes):
    print("\n--- 1. REGISTRO DE CLIENTE ---")
    nombre = pedir_texto("Ingrese nombre del cliente: ").title()
    rut = pedir_texto("Ingrese RUT del cliente (ej. 12345678-9): ").upper()
    numero_cuenta = pedir_texto("Ingrese número de cuenta corriente: ")

    # Guardar registro como sublista dentro de la lista clientes
    clientes.append([nombre, rut, numero_cuenta])

    print("\n-> Cliente registrado correctamente.")
    print(f"Nombre: {nombre} | RUT: {rut} | Cuenta: {numero_cuenta}")

def ingresar_movimiento(movimientos):
    print("\n--- 2. REGISTRO DE MOVIMIENTO ---")
    numero_cuenta = pedir_texto("Ingrese número de cuenta corriente: ")
    tipo_movimiento = pedir_tipo_movimiento()
    fecha = pedir_fecha("Ingrese fecha del movimiento (DD/MM/AAAA): ")
    monto = pedir_monto_positivo("Ingrese monto del movimiento: $")
    glosa = pedir_texto("Ingrese glosa del movimiento: ")

    movimientos.append([numero_cuenta, tipo_movimiento, fecha, monto, glosa])

    print("\n-> Movimiento registrado correctamente.")
    print(f"Cuenta: {numero_cuenta} | Tipo: {tipo_movimiento} | Fecha: {fecha}")
    print(f"Monto: ${monto} | Glosa: {glosa}")

def ingresar_tef(transferencias):
    print("\n--- 3. REGISTRO DE TRANSFERENCIA TEF ---")
    numero_cuenta = pedir_texto("Ingrese número de cuenta de origen: ")
    fecha = pedir_fecha("Ingrese fecha de la transferencia (DD/MM/AAAA): ")
    hora = pedir_texto("Ingrese hora de la transferencia (HH:MM): ")
    monto = pedir_monto_positivo("Ingrese monto de la transferencia: $")
    banco_destino = pedir_texto("Ingrese banco de destino: ").title()
    rut_destinatario = pedir_texto("Ingrese RUT del destinatario: ").upper()
    cuenta_destino = pedir_texto("Ingrese número de cuenta de destino: ")
    comentario = pedir_texto("Ingrese comentario de la transferencia: ")

    transferencias.append([
        numero_cuenta, fecha, hora, monto,
        banco_destino, rut_destinatario, cuenta_destino, comentario
    ])

    print("\n-> Transferencia registrada correctamente.")
    print(f"Origen: {numero_cuenta} | Monto: ${monto}")
    print(f"Destino: {banco_destino} - Cuenta: {cuenta_destino} - RUT: {rut_destinatario}")

def ingresar_pago_digital(pagos):
    print("\n--- 4. REGISTRO DE PAGO DIGITAL ---")
    numero_cuenta = pedir_texto("Ingrese número de cuenta corriente: ")
    comercio = pedir_texto("Ingrese nombre del comercio o servicio: ").title()
    fecha = pedir_fecha("Ingrese fecha del pago (DD/MM/AAAA): ")
    monto = pedir_monto_positivo("Ingrese monto del pago: $")
    metodo = pedir_texto("Ingrese método de pago (ej. Débito, Webpay, QR): ").title()

    pagos.append([numero_cuenta, comercio, fecha, monto, metodo])

    print("\n-> Pago digital registrado correctamente.")
    print(f"Cuenta: {numero_cuenta} | Comercio: {comercio} | Monto: ${monto} ({metodo})")

def ingresar_reclamo(reclamos):
    print("\n--- 5. REGISTRO DE RECLAMO ---")
    numero_cuenta = pedir_texto("Ingrese número de cuenta afectada: ")
    fecha = pedir_fecha("Ingrese fecha del reclamo (DD/MM/AAAA): ")
    motivo = pedir_texto("Describa el motivo del reclamo: ")
    estado = "Pendiente"

    reclamos.append([numero_cuenta, fecha, motivo, estado])

    print("\n-> Reclamo registrado correctamente.")
    print(f"Cuenta: {numero_cuenta} | Fecha: {fecha} | Estado: {estado}")

def consultar_registros(clientes, movimientos, transferencias, pagos, reclamos):
    print("\n--- 6. CONSULTAR REGISTROS ---")
    print("1. Ver Clientes")
    print("2. Ver Movimientos")
    print("3. Ver Transferencias (TEF)")
    print("4. Ver Pagos Digitales")
    print("5. Ver Reclamos")

    try:
        sub_opcion = int(input("Seleccione qué desea consultar (1-5): "))
    except ValueError:
        print("Error: Debe ingresar un número válido.")
        return

    if sub_opcion == 1:
        print("\n[LISTADO DE CLIENTES]")
        if not clientes:
            print("No hay clientes registrados.")
        for i, c in enumerate(clientes, start=1):
            print(f"{i}. Nombre: {c[0]} | RUT: {c[1]} | Cuenta: {c[2]}")

    elif sub_opcion == 2:
        print("\n[LISTADO DE MOVIMIENTOS]")
        if not movimientos:
            print("No hay movimientos registrados.")
        for i, m in enumerate(movimientos, start=1):
            print(f"{i}. Cuenta: {m[0]} | {m[1]} | Fecha: {m[2]} | Monto: ${m[3]} | Glosa: {m[4]}")

    elif sub_opcion == 3:
        print("\n[LISTADO DE TRANSFERENCIAS TEF]")
        if not transferencias:
            print("No hay transferencias registradas.")
        for i, t in enumerate(transferencias, start=1):
            print(f"{i}. Origen: {t[0]} | {t[1]} {t[2]} | Monto: ${t[3]} -> {t[4]} (Cta: {t[6]})")

    elif sub_opcion == 4:
        print("\n[LISTADO DE PAGOS DIGITALES]")
        if not pagos:
            print("No hay pagos digitales registrados.")
        for i, p in enumerate(pagos, start=1):
            print(f"{i}. Cuenta: {p[0]} | Comercio: {p[1]} | Fecha: {p[2]} | Monto: ${p[3]} | {p[4]}")

    elif sub_opcion == 5:
        print("\n[LISTADO DE RECLAMOS]")
        if not reclamos:
            print("No hay reclamos registrados.")
        for i, r in enumerate(reclamos, start=1):
            print(f"{i}. Cuenta: {r[0]} | Fecha: {r[1]} | Estado: {r[3]} | Motivo: {r[2]}")

    else:
        print("Error: Opción de consulta fuera de rango (1-5).")

# Función Principal
def main():
    # Listas principales para almacenar los datos en memoria
    clientes = []
    movimientos = []
    transferencias = []
    pagos_digitales = []
    reclamos = []

    opcion = 0
    while opcion != 7:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción (1-7): "))

            if opcion == 1:
                ingresar_cliente(clientes)
            elif opcion == 2:
                ingresar_movimiento(movimientos)
            elif opcion == 3:
                ingresar_tef(transferencias)
            elif opcion == 4:
                ingresar_pago_digital(pagos_digitales)
            elif opcion == 5:
                ingresar_reclamo(reclamos)
            elif opcion == 6:
                consultar_registros(clientes, movimientos, transferencias, pagos_digitales, reclamos)
            elif opcion == 7:
                print(f"\nGracias por utilizar {BANCO_NOMBRE}. ¡Hasta pronto!")
            else:
                print("Error: Debe seleccionar una opción entre 1 y 7.")

        except ValueError:
            print("Error: Ingrese solo números enteros para seleccionar una opción.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()