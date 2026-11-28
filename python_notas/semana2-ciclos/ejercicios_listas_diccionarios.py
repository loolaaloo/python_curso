#---------- Ejercicios de Listas y Diccionarios ---------
#Le pedí a la IA una lista de ejercicios para reforzar los conceptros de listas y diccionarios
#pues ha mencionado que son de mucha utilidad más adelante.
"""
EJERCICIOS:
--- Listas ---
1. Crea una lista vacía de frutas. Agrega tres con append.
   Agrega una más al inicio con insert. Imprime la lista.
2. Tienes otra lista con ["uva", "kiwi"]. Únela a la primera con extend.
   Después invierte el orden con reverse() e imprímela.
3. Quita la última fruta con pop() y guárdala en una variable.
   Imprime la fruta que quitaste y cómo quedó la lista.
4. Pide números al usuario hasta que escriba 0, guárdalos en una lista
   (con append) y al final muestra la lista, su suma y el mayor
   (puedes usar sum() y max()).

--- Diccionarios ---
5. Crea un diccionario con 3 alumnos y su calificación.
   Imprime la calificación de uno con [] y de otro con get.
6. Pide un nombre. Con get, muestra su calificación o "No existe"
   si no está en el diccionario.
7. Agrega un alumno nuevo y cambia la calificación de otro
   usando update.
8. Recorre el diccionario con un for e imprime "nombre: calificación".
   Después imprime solo los nombres (keys) y solo las calificaciones (values).
9. Quita un alumno con pop y muestra qué calificación tenía.

--- Reto final (junta todo) ---
10. Una lista de la compra con menú: 1) Agregar, 2) Quitar,
    3) Ver lista, 4) Salir. Se repite con while True hasta elegir 4.
    (Pista: es el menú que ya hiciste, pero ahora cada opción
    modifica una lista con append, remove o pop.)
"""

#Ejercicios 1-3:
def main1():
    frutas = []
    frutas.append("limon")
    frutas.append("manzana")
    frutas.append("sandia")
    frutas.insert(0,"melon")
    print(frutas)
    frutas2=["lima","pepino"]
    frutas.extend(frutas2)
    frutas.reverse()
    print(f"Lista de frutas: \n{frutas}")
    variable = frutas.pop(5)
    print(f"fruta eliminada: {variable}")
    print(f"Lista de frutas sin {variable}: {frutas}")
#main1()

#Ejercicio 4:
def main2():
    lista=[]
    while True:
        numero = int(input("Escribe un número: "))
        if numero == 0:
            break
        lista.append(numero)
    print(lista)
    print(sum(lista))
    print(max(lista))
#main2()
#he aprendido que si la lista esta vacia .max da error, entonces:
#tambien he aprendido que una lista vacía da false. Por eso podemos
#mejorar el código.
def main2x():
    numeros = []
    while True:
        numero = int(input("Escribe un número: "))
        if numero == 0:
            break
        numeros.append(numero)
    print(numeros)
    if numeros:
        print(max(numeros))
        print(sum(numeros))
    else: #caso false ( lista vacía )
        print("lista vacía...")
#main2x()

#Ejercicio 5 y 6:

def main3():
    alumnos = {"pepito" : "6", "toñito" : "9" , "tomasito" : "10"}
    print(alumnos["toñito"])
    print(alumnos.get("pepito"))
    nuevo_alumno = input("Ingrese alumno: ")
    print(alumnos.get((f"{nuevo_alumno}"), "No existe"))
#main3()

#Para este ejercicio, aprendí que en un diccionario los values también pueden ser guardados como ints.
#Puesto que los deje como str con los "", y al ser calificaciones en un futuro para maniobrar con ellas
#será bueno tenerlas como enteros.
#IMPORTANTE: También he aprendido que no es necesario colocar f"{}" para la funcion .get
#nuevo alumno ya es texto, al imprimir (print) la variable que ya es texto, no es necesario.

#Ejercicio  7:
def main4():
    alumnos = {"pepito": 7}
    print(alumnos)
    alumnos["toñito"] = 8 #notese que ahora son enteros.
    print(alumnos)
    alumnos.update({"pepito": 9})
    print(alumnos)
#main4()

#Ejercicio 8:

def main5():
    alumnos = {"pepito": 8, "toñito" : 5, "roberto" : 10, "carlitos" : 7}
    for alumno in alumnos:
        print(f"Nombre: {alumno}, calificación: {alumnos[alumno]}")
    for nombre in alumnos.keys():
        print(nombre)
    for calificacion in alumnos.values():
        print(calificacion)
#main5()

#Ejercicio 9:

def main6():
    alumnos = {"pepito": 8, "toñito" : 5, "roberto" : 10, "carlitos" : 7}
    print(alumnos)
    calificación = alumnos.pop("toñito")
    print(calificación)
    print(alumnos)
#main6()

#Ejercicio 10:

def main10():
    lista_compras = []
    def main():
        menu()
    def menu():
        while True:
            print("""
1) Agregar
2) Quitar
3) Ver lista
4) Salir.
            """)
            eleccion = input("Seleccione una opción: ").strip().lower()
            if eleccion == "1":
                producto =input("Producto: ")
                lista_compras.append(producto)
            elif eleccion == "2":
                producto = input("Producto a quitar: ")
                if producto in lista_compras:
                    lista_compras.remove(producto)
                else:
                    print("Opción inválida...")
            elif eleccion == "3":
                print(lista_compras)
            elif eleccion == "4":
                break
            else:
                print("Opción inválida...")
    main()
main10()