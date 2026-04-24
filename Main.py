from Cliente import Cliente
from PilaUrgentes import PilaUrgentes
from ColaAtencion import ColaAtencion
from datetime import date

def leer_texto(mensaje):
    while True:
        texto = input(mensaje)
        if texto.isalpha():
            return texto
        print("Error: solo letras")

def leer_fecha():
    while True:
        try:
            año = int(input("Año: "))
            mes = int(input("Mes: "))
            dia = int(input("Día: "))

            if año < 0 or mes < 1 or mes > 12 or dia < 1 or dia > 31:
                print("Fecha inválida")
                continue

            return date(año, mes, dia)
        except:
            print("Ingrese números válidos")

def existe_cliente(clientes, nuevo):
    for c in clientes:
        if (c.nombre.lower() == nuevo.nombre.lower() and
            c.tipo_cita.lower() == nuevo.tipo_cita.lower() and
            c.fecha == nuevo.fecha):
            return True
    return False

def main():
    clientes = []
    atendidos = []
    pila = PilaUrgentes()
    colas = ColaAtencion()

    while True:
        print("""
1. Registrar cliente
2. Mostrar colas
3. Atender cliente
4. Ver pila urgentes
5. Eliminar cliente
6. Ver historial
7. Salir
        """)

        opcion = input("Seleccione: ")

        if opcion == "1":
            try:
                nombre = leer_texto("Nombre: ")
                tipo = input("Tipo (Extracción/Limpieza/Calzas/Diagnóstico): ")
                prioridad = input("Prioridad (Urgente/Normal): ")
                fecha = leer_fecha()

                cliente = Cliente(nombre, tipo, prioridad, fecha)

                if existe_cliente(clientes, cliente):
                    print("Cliente duplicado")
                else:
                    clientes.append(cliente)
                    colas.agregar(cliente)
                    pila.agregar(cliente)
                    print("Cliente registrado")

            except Exception as e:
                print("Error:", e)

        elif opcion == "2":
            colas.mostrar()

        elif opcion == "3":
            # PRIORIDAD: urgentes primero
            if pila.pila:
                cliente = pila.pila.pop()
                print(f"Atendiendo URGENTE: {cliente}")
                colas.eliminar(cliente.nombre)
                atendidos.append(cliente)

            else:
                cliente = colas.atender_round_robin()
                if cliente:
                    print(f"Atendiendo (Round Robin): {cliente}")
                    atendidos.append(cliente)
                else:
                    print("No hay clientes")

        elif opcion == "4":
            pila.mostrar()

        elif opcion == "5":
            nombre = input("Nombre a eliminar: ")
            eliminado = colas.eliminar(nombre)
            pila.eliminar(nombre)

            if eliminado:
                print("Cliente eliminado")
            else:
                print("Cliente no encontrado")

        elif opcion == "6":
            print("\n=== HISTORIAL ===")
            if not atendidos:
                print("Vacío")
            else:
                for c in atendidos:
                    print(c)

        elif opcion == "7":
            print("Saliendo...")
            break

        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()