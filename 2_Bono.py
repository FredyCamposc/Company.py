# 2️⃣ Función para calcular el bono

def calcular_bono(sueldo, porcentaje):
    bono = sueldo * (porcentaje / 100)
    total = sueldo + bono
    return total