
def mostrar_mensaje_despedida():
    print("\n👋 Gracias por usar el sistema de PyCompany. ¡Hasta pronto!")

def menu():
    nombre = None
    edad = None
    cargo = None
    sueldo = None
    porcentaje = None
    total = None

    while True:
        print("====== 🏢PYCOMPANY ======")
        print("1. Ingresar datos del empleado")
        print("2. Calcular bono")
        print("3. Mostrar resumen")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre, edad, cargo, sueldo, porcentaje = ingresar_datos()

        elif opcion == "2":
            if sueldo is not None and porcentaje is not None:
                total = calcular_bono(sueldo, porcentaje)
                print(f"💰 Bono calculado correctamente. Total con bono: ${total:,.0f}\n")
            else:
                print("⚠️ Primero debe ingresar los datos del empleado.\n")

        elif opcion == "3":
            if nombre and total:
                mostrar_resumen(nombre, edad, cargo, total)
            else:
                print("⚠️ Debe ingresar datos y calcular el bono antes de ver el resumen.\n")

        elif opcion == "4":
            mostrar_mensaje_despedida()
            break

        else:
            print("❌ Opción inválida. Intente nuevamente.\n")

if __name__ == "__main__":
    menu()