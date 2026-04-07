valor = int(input("Ingresa el valor del 0 al 100: "))

match valor:
    case n  if valor >= 0 and valor <= 59 :
        print("REPROBADO!")
    case n if valor  >= 60 and valor <= 69:
        print("Aprobado")
    case n if valor >= 70 and valor <= 79:
        print(f"Aceptado")
    case n if valor >= 80 and valor <= 89:
        print(f"Buena")
    case n if valor >= 90 and valor <= 100:
        print(f"Excelente")
    case _:
        print(f"Valor invalido el numero {valor} no esta dentro del rango")