print("=======================================================")
print("                CALCULADORA")
print("=======================================================")

while True:
    print("")
    print("Bienvenido qué operación quieres que resuelva")
    print("1-Suma")
    print("2-Resta")
    print("3-Multiplicación")
    print("4-División")
    print("5-Potencia")
    print("6-Radicación")
    print("7-salir")
    print("----------------------------------------------------")

    opcion = input("Ingrese un numero: ")

    if opcion == "1":
        numero1 = input("Ingrese el primer numero: ")
        numero1 = int(numero1)
        numero2 = input("Ingrese el segundo numero: ")
        numero2 = int(numero2)
        print("El resultado de la operación es:", numero1 + numero2)

    elif opcion == "2":
        numero1 = input("Ingrese el primer numero: ")
        numero1 = int(numero1)
        numero2 = input("Ingrese el segundo numero: ")
        numero2 = int(numero2)
        print("El resultado de la operacion es:", numero1 - numero2)

    elif opcion == "3":
        numero1 = input("Ingrese el primer numero: ")
        numero1 = int(numero1)
        numero2 = input("Ingrese el segundo numero: ")
        numero2 = int(numero2)
        print("El resultado de la operación es:", numero1 * numero2)

    elif opcion == "4":
        numero1 = input("Ingrese el primer numero: ")
        numero1 = int(numero1)
        numero2 = input("Ingrese el segundo numero: ")
        numero2 = int(numero2)
        print("El resultado de la operación es:", numero1 / numero2)

    elif opcion == "5":
        numero1 = input("Ingrese el primer numero: ")
        numero1 = int(numero1)
        numero2 = input("Ingrese el segundo numero: ")
        numero2 = int(numero2)
        print("El resultado de la operación es:", numero1 ** numero2)

    elif opcion == "6":
        numero1 = input("Ingrese el primer numero: ")
        numero1 = int(numero1)
        numero2 = input("Ingrese el segundo numero: ")
        numero2 = int(numero2)
        print("El resultado de la operación es:", numero1 ** (1/numero2))

    elif opcion == "7":
        print("Gracias por usar la calculadora")
        break

    else:
        print("Opción incorrecta. Intenta de nuevo.")

    print("==================================")
    print("      HASTA LA PROXIMA")
    print("==================================")

          
        

       
