edad = int ((input("Ingresa un numero (Edad): ")))

if edad >= 18:
    print(f"Eres mayor de edad")
else:
    print(f"eres menor de edad")



calificacion = int((input("inigresa una calificacion  del 1 al 7: ")))

if calificacion == 7:
    print("excelente")
elif calificacion == 6:
    print("muy bien")
elif calificacion == 5:
    print("Bien")
elif calificacion < 4:
    print("Insuficiente")
else:
    print("Valor incorrecto")



numero = int((input("Ingresa un numero entero: ")))

if numero >= 0:
    if numero == 0:
        print("Es cero")
    else:
        print("numero positivo")
else:
    print("numero negativo")