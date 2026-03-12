#CAJERO AUTOMATICO
saldo = 0
historial = []

while True:
    print("\n--- CAJERO AUTOMÁTICO ---")
    print("1. Ingresar dinero")
    print("2. Sacar dinero")
    print("3. Ver saldo")
    print("4. Ver historial")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        cantidad = float(input("¿Cuánto dinero desea ingresar?: "))
        fecha = input("Ingrese la fecha del ingreso: ")

        saldo += cantidad
        historial.append(f"Ingreso: ${cantidad} | Fecha: {fecha}")

        print("Dinero ingresado correctamente.")

    elif opcion == "2":
        if saldo == 0:
            print("No hay dinero para sacar.")
        else:
            cantidad = float(input("¿Cuánto dinero desea sacar?: "))
            fecha = input("Ingrese la fecha del retiro: ")

            if cantidad > saldo:
                print("No tienes saldo suficiente.")
                opcion2 = input(f"¿Desea sacar los ${saldo} disponibles? (si/no): ")

                if opcion2.lower() == "si":
                    historial.append(f"Retiro: ${saldo} | Fecha: {fecha}")
                    saldo = 0
                    print("Se retiró todo el dinero disponible.")
            else:
                saldo -= cantidad
                historial.append(f"Retiro: ${cantidad} | Fecha: {fecha}")
                print("Retiro realizado correctamente.")

    elif opcion == "3":
        ver = input("¿Desea ver su saldo actual? (si/no): ")
        if ver.lower() == "si":
            print(f"Su saldo actual es: ${saldo}")

    elif opcion == "4":
        if len(historial) == 0:
            print("No hay movimientos registrados.")
        else:
            print("\n--- HISTORIAL DE MOVIMIENTOS ---")
            for movimiento in historial:
                print(movimiento)

    elif opcion == "5":
        print("Gracias por usar el cajero automático.")
        break

    else:
        print("Opción no válida.")