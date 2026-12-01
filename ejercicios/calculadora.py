print("CALCULADORA DE OPERACIONES BASICAS")

opcion = int(input("""Inserta por favor la opcion que deseas realizar: 
               1: Suma
               2: Resta
               3: Multiplicacion
               4: Division
               5: potenciacion"""))

match opcion:
    case 1:
        print("Elegiste la opcion de suma")
        numero_1 = input("Inserta el primer numero: ")
        numero_2 = input("Inserta el segundo numero: ")
        resultado = numero_1 + numero_2
        print(f"El resultado de {numero_1} + {numero_2} es igual a {resultado}")
    case 2:
        print("Elegiste la opcion de resta")
        numero_1 = input("Inserta el primer numero: ")
        numero_2 = input("Inserta el segundo numero: ")
        resultado = numero_1 - numero_2
        print(f"El resultado de {numero_1} - {numero_2} es igual a {resultado}")
    case 3:
        print("Elegiste la opcion de multiplicacion")
        numero_1 = input("Inserta el primer numero: ")
        numero_2 = input("Inserta el segundo numero: ")
        resultado = numero_1 * numero_2
        print(f"El resultado de {numero_1} * {numero_2} es igual a {resultado}")
    case 4:
        print("Elegiste la opcion de division")
        numero_1 = input("Inserta el primer numero: ")
        numero_2 = input("Inserta el segundo numero: ")
        resultado = numero_1 / numero_2
        print(f"El resultado de {numero_1} / {numero_2} es igual a {resultado}")
    case 5:
        print("Elegiste la opcion de potencia")
        numero_1 = int(input("Inserta el primer numero: "))
        numero_2 = int(input("Inserta el segundo numero: "))
        resultado = numero_1 ** numero_2
        print(f"El resultado de {numero_1} ** {numero_2} es igual a {resultado}")
    case _:
        print("opcion no valida")