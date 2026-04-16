def calcular_sueldo(horas, pago_por_hora):
    if horas <= 40:
        return horas * pago_por_hora
    else:
        horas_extra = horas - 40
        return (40 * pago_por_hora) + (horas_extra * pago_por_hora * 2)

def mostrar_resultado(sueldo):
    print(f"El sueldo total es: S/ {sueldo:.2f}")

def main():
    horas = float(input("Ingrese horas trabajadas: "))
    pago = float(input("Ingrese pago por hora: "))

    sueldo = calcular_sueldo(horas, pago)
    mostrar_resultado(sueldo)

if __name__ == "__main__":
    main()
    