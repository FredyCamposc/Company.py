# 3️⃣ Función para mostrar el resumen
def mostrar_resumen(nombre, edad, cargo, total):
    print("\n🧾 --- Resumen del Empleado ---")
    print(f"👤 Nombre: {nombre}")
    print(f"🎂 Edad: {edad} años")
    print(f"💼 Cargo: {cargo}")
    print(f"💵 Sueldo total con bono: ${total:,.0f}")
    print("-------------------------------\n")