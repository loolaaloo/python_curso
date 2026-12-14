#------------- Ejercicios excepciones -------------
#Como en cada sección del curso, le pedí a la IA, ejercicios para practicar y reforzar los conocimientos
"""
EJERCICIOS DE EXCEPCIONES

--- Calentamiento ---
1. Pide dos números y muestra su división.
   Si el segundo es 0, avisa "No se puede dividir entre cero".
   Si escribe letras, avisa "Escribe solo números".
   (Pista: dos except distintos, ZeroDivisionError y ValueError.)

2. Pide un número entero y no te sueltes hasta que lo escriba bien.
   Si escribe letras, muestra un aviso y vuelve a pedirlo.
   Al final muestra el número.
   (Pista: while True + try/except + break. Para salir del ciclo,
   el break va en el try, o en el else, cuando todo salió bien.)

3. Pide un índice del 0 al 4 y muestra el elemento de una lista
   de 5 frutas. Maneja IndexError si el índice no existe
   y ValueError si no escribe un número.

--- Arreglar programas viejos ---
4. Toma tu juego de adivinar el número. Haz que no se rompa
   si escriben letras: debe avisar y volver a pedir, sin
   contar ese intento.
   (Pista: usa continue dentro del except.)

5. Toma tu lista de la compra con menú. Agrega que la opción
   "Quitar" no use if producto in lista, sino try/except
   con ValueError. Compara las dos formas: ¿cuál te parece más clara?

6. Toma tu tabla de multiplicar. Que no se rompa si escriben
   letras, y que pida el número de nuevo.

--- Diccionarios y KeyError ---
7. Con un diccionario de alumnos y calificaciones, pide un nombre
   y muestra su calificación con alumnos[nombre] (sin get).
   Maneja KeyError para avisar "No existe".
   Después compárala con la versión que usa get: ¿cuál prefieres?

--- Reto final: calculadora con memoria ---
8. Una calculadora con menú que se repite hasta elegir salir:

   1) Sumar
   2) Restar
   3) Multiplicar
   4) Dividir
   5) Ver historial
   6) Salir

   - Cada operación pide dos números. Si escribe letras, avisa
     y vuelve a pedirlos (sin salir del programa).
   - Dividir entre cero muestra un aviso, sin romperse.
   - Cada resultado correcto se guarda en una lista de historial,
     con un texto como "5 + 3 = 8".
   - Ver historial muestra todas las operaciones, o "Aún no hay
     operaciones" si la lista está vacía.
   - Una opción inválida avisa y regresa al menú.

   Debe usar: while, if/elif o match, try/except, lista, funciones.
"""
#Ejercicio 1:
def main1():
    def get_divisor_dividendo():
        while True:
            try:
                divisor = int(input("Ingrese el divisor: "))
                dividendo = int(input("Ingrese el dividendo: "))
            except ValueError:
                print("Eso no es un número...")
            else:
                return (divisor,dividendo)
    def main():
        try:
            resultado = get_divisor_dividendo()
            print(resultado[1]/resultado[0])
        except ZeroDivisionError:
            print("No se pude dividir por cero...")
    main()
#main1()
#Este ejercicio lo compliqué un poco, sin embargo, la IA lo revisó y verifico que es correcto
#e incluso mas completo, adjunto la versión sencilla:
def main1_s():
    def main():
        try:
            dividendo = int(input("Dividendo: "))
            divisor = int(input("Divisor: "))
            print(dividendo / divisor)
        except ValueError:
            print("Escribe solo números")
        except ZeroDivisionError:
            print("No se puede dividir entre cero")

    main()
#main1_s()

#Ejercicio 2:
def main2():
    while True:
        try:
            numero = int(input("Ingrese un número: "))
        except ValueError:
            print("Eso no es un número...")
        else:
            print(f"el número es: {numero}")
            break
#main2()
#Hay otra manera de hacerlo:
def main2_1():
    while True:
        try:
            numero = int(input("Ingrese un número: "))
            print(f"el número es: {numero}")
            break
        except ValueError:
            print("Eso no es un número...")
#main2_1()
#Este funciona porque en caso de ser una entrada válida, ejecuta las siguentes líneas
#que son imprimir el break, en caso de que marque error ejecuta el bloque de except

#Ejercicio 3:
def main3():
    lista_frutas=["limon", "sandia", "fresa", "manzana", "pera"]
    while True:
        try:
            eleccion = int(input("Elija un índice 0-4: "))
            print(lista_frutas[eleccion])
            break
        except ValueError:
            print("No es un núermo...")
        except IndexError:
            print("Número inválido...")
#main3()
#aqui note algo imoprtante, porque intente poner:
#else:
#    print(lista_frutas[eleccion])
#    break
#y quitar el print-break del try,
#pero guarda el numero en eleccion, y todo sale bien, el problema 
#llega cuando va a imprimit la lista, pues esta fuera del rango,por 
#eso impimir la lista debe ir el el try, por si pasa un error

#Ejercicio 4:
def main4():
    import random
    num_intentos = 0
    lista=list(range(1,101))
    eleccion = random.choice(lista)
    print(eleccion)
    while True:
        try:
            eleccion_usuario = int(input("Elije un número del 1-100: "))
        except ValueError:
            print("Solo números...")
        else:
            num_intentos += 1
            if eleccion_usuario <= 0:
                print("Fuera de rango...")
            elif eleccion_usuario == eleccion:
                print("¡Adivinaste!")
                print(f"número de intentos: {num_intentos}")
                break
            elif eleccion_usuario < eleccion:
                print("Más arriba...")
            else:
                print("Más abajo...")
#main4()

#Ejercicio 5:
def main5():
    lista = []
    while True:
        print("1)Agregar\n2)Quitar\n3)Ver lista\n4)Salir")
        try:
            opcion = int(input("Elije una opcion: "))
            if opcion == 1:
                producto = input("Ingrese el producto: ")
                lista.append(producto)
            elif opcion == 2:
                producto = input("Ingrese el producto: ")
                try:
                    lista.remove(producto)
                except ValueError:
                        print("Porducto no esta en la lista")
            elif opcion == 3:
                print(lista)
            elif opcion == 4:
                break
            else:
                print("Opción inválida...")
        except ValueError:
            print("Opción inválida...")
#main5()
#Ha y una manera más limpia de hacer el 5 y por lo que comenta la IA
#mas segura para cuando crezca el código, si llegase a suceder, claro:
def main5_1():
    lista = []
    while True:
        print("1)Agregar\n2)Quitar\n3)Ver lista\n4)Salir")
        try:
            opcion = int(input("Elija una opción:"))
        except ValueError:
            print("Opción inválida...")
            continue
        if opcion == 1:
            producto = input("Ingrese el producto: ")
            lista.append(producto)
        elif opcion == 2:
            producto = input("Ingrese el producto: ")
            try:
                lista.remove(producto)
            except ValueError:
                print("Producto no está en la lista")
        elif opcion == 3:
            print(lista)
        elif opcion == 4:
            break
        else:
            print("Opción inválida...")
#main5_1()
#En este código queda más claro el uso de continue, no pasa a la siguente linea como pass
#lo que hace es omitir todo lo que sigue del ciclo (while), una manera de interpretarlo:
#"sigue al siguente paso del ciclo"... Salta todo el cuerpo del while.
#Solo se pude usar dentro de ciclos (for y while).
#El codigo queda mas limpio porque el try solo ocupa dos lineas y no todo el programa.

#Ejercicio 6

def main6():
    def tabla_multiplicar():
        while True:
            try:
                n = int(input("Ingrese un número: "))
                tabla(n)
                break
            except ValueError:
                print("solo números enteros...")

    def tabla(numero):
        for j in range(1,11):
            print(f"{numero}*{j}={numero*j}")
    def main():
        while True:
            tabla_multiplicar()
            continuar = input("¿Deseas continuar con otro número?: ").strip().lower()
            if continuar == "no":
                break
            elif continuar == "si":
                pass
            else:
                print("opción inválida...")
    main()
#main6()

#Ejercicio 7:
def main7():
    lista_alumnos = {"luis" : 10, 
    "juan": 8, "pepe": 6, "juanito alcachofa": 7, "mariana": 10}
    while True:
        try:
            nombre = input("Elije un estudiante...")
            print(lista_alumnos[nombre])
        except KeyError:
            print("este estudiante no está en la lista...")
#main7()
#segunda versión:
def main7_1():
    lista_alumnos = {"luis" : 10, 
    "juan": 8, "pepe": 6, "juanito alcachofa": 7, "mariana": 10}
    while True:
            nombre = input("Elije un estudiante...")
            print(lista_alumnos.get(nombre, "este estudiante no está en la lista..."))
#main7_1()

#Reto final:
def ret_final():
    def main():
        historial=[]
        while True:
            print("1) Sumar \n2) Restar\n3) Multiplicar \n4) Dividir \n5) Ver historial \n6) Salir")
            try:
                opcion = int(input("Elija una opción: "))
            except ValueError:
                print("Opción inválida...")
            else:
                match opcion:
                    case 1:
                        suma(historial)
                    case 2:
                        resta(historial)
                    case 3:
                        multiplicar(historial)
                    case 4:
                        dividir(historial)
                    case 5:
                        get_historial(historial)
                    case 6:
                        print("Adiós :D")
                        break
                    case _:
                        print("Opción inválida...")
    def suma(historial):
        while True:
            try:
                sumando_1 = int(input("Ingrese el primer sumando: "))
                sumando_2 = int(input("Ingrese el segundo sumando: "))
            except ValueError:
                print("Solo números enteros... Intente de nuevo")
            else:
                resultado = sumando_1 + sumando_2
                historial.append(f"{sumando_1}+{sumando_2} = {resultado}")
                print(f"Resultado: {resultado}")
                break
    def resta(historial):
        while True:
            try:
                minuendo = int(input("Ingrese el minuendo: "))
                sustraendo = int(input("Ingrese el sustraendo: "))
            except ValueError:
                print("Solo números enteros... Intente de nuevo")
            else:
                resultado = minuendo - sustraendo
                historial.append(f"{minuendo}-{sustraendo} = {resultado}")
                print(f"Resultado: {resultado}")
                break
    def multiplicar(historial):
        while True:
            try:
                multiplicando = int(input("Ingrese el multiplicando: "))
                multiplicador = int(input("Ingrese el multiplicador: "))
            except ValueError:
                print("Solo números enteros... Intente de nuevo")
            else:
                resultado = multiplicando * multiplicador
                historial.append(f"{multiplicando}+{multiplicador} = {resultado}")
                print(f"Resultado: {resultado}")
                break
    def dividir(historial):
        while True:
            try:
                dividendo = int(input("Ingrese el dividendo: "))
                divisor = int(input("Ingrese el divisor: "))
                resultado = dividendo / divisor
            except ValueError:
                print("Solo números enteros... Intente de nuevo")
            except ZeroDivisionError:
                print("No se puede dividir por cero... Intente de nuevo")
            else:
                historial.append(f"{dividendo} / {divisor} = {resultado}")
                print(f"Resultado: {resultado}")
                break
    def get_historial(historial):
        print(historial)
    main()
ret_final()