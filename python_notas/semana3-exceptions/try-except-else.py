#----------- try/except/else -----------
#Try es una keyword (recuerda que junto a for, while, def, if...)
#Try define un bloque de código que python (el interprete), intentará ejecutar
#pero que puede generar una excepción, si ocurre un error python detiene su ejecución
#y transfiere el control al bloque except, para manejar el error de forma controlada.
#Esto evita que el programa se detenga abruptamente.

#Ejemplo:
def main():
    try:  #intenta ejecutar este bloque de codigo.
        x = int(input("What´s x?: "))
        print(f"s is equal to: {x}")
    except ValueError:  #aqui coloco en caso de un error especifico que hacer.
        print("x is no an integer...")
#main()
#Puedes colocar en el except que cualquier error, descartando que sea uno solo, si no todos los posibles.
#Pero eso es una mala practica que puede generar bugs.
#Lo mejor es tener listos los errores que podrían suceder.

#En el vídeo se menciona que no es necesariamente la mejor manera de hacerlo.
def main1():
    try:
        x = int(input("What´s x?: "))
    except:
        print("x is no an integer...")
    print(f"x is equal to: {x}")
#main1()
#Esto por lo que veo hace las cosas mas limpias, pero agrega un error al programa.
#En caso de que NO sea un integer seguirá imprimiendo x.
#Arroja NameError en el vídeo, sin embargo a mi me arroja UnboundLocalError.
#UnboundLocalError es una subclase de NameError, aplica para cuando esto sucede dentro
#de una función definida, gracias a que cada ejemplo yo lo defino en una funcion para acrotar documentos.
#Sin embargo esto sucede por: Ocurre típicamente por errores de escritura 
#(typos) o si se usa una variable que nunca se definió en el nivel del módulo.

#Uno pensaría que este error sucede por el scoope de la variable x, que está definida en ciertos bloque de try.
#Pero no es así. Cuando el usuario "entrega" algo que no es un entero, inmediatamente int arroja un error
#esto sucede inmediatamente, por lo que x nunca llega a existir, sin embargo, el progama intenta imprimir esto
#es decir imprimir una variable que no existe o no esta definida (NameError)

#----------------Esto se resuelve con Else: --------------
#Anteriormente usabamos else para decir "en caso de que nada de todo esto sea verdadero, haz esto".
#Pero aquí tiene un uso diferente, lo podemos pensar como "si no hubo ningún error, entonces haz esto".
#Por lo que podemos arreglar el código así:
def main2():
    try:
        x = int(input("What´s x?: "))
    except ValueError:
        print("x is no an integer...")
    else:       #en caso de que todo haya salido bien, entonces haz esto: es decir (más claro), en caso de que
        print(f"x is equal to: {x}")    #no haya sucedido un error.
#main2()

#Algo importante que noté, tal vez obvio, pero lo anotaré, exception, no termina el programa
#termina de ejeciutar su bloque de codigo y sigue a la siguente, en este caso como no hay másd
#termina, pero eso no significa que haya terminado por culpa del exception.

#Esto es muy útil para los ejercicios anteriormente realizados:
#Pedirle al usuario enteros hasta que los escriba:
def main3():
    while True:
        try:
            x = int(input("What´s x?: "))
        except ValueError:
            print("x is no an integer...")
        else:
            break
    print(f"x equals to {x}")
#main3()

#En el vídeo se hace una propuesta interesante, hace una funcion que fuerce al usuario a dar un "integer"
#pero ademas la funcion con return te da en las manos el valor de el entero que dio el usuario.
def main4():
    def get_int():
        while True:
            try:
                x = int(input("What´s x?: "))
            except ValueError:
                print("x is no an integer...")
            else:
                break
        return x
    def main():
        x = get_int()
        print(f"x equals to {x}")
    main()
#main4()
#Aqui he aprendido algo nuevo, que return tambien funciona como break, rompe un loop y ademas devuelve un valor.
#Por lo que se puede simplificar todavía más este código:
def main5():
    def get_int():
        while True:
            try:
                x = int(input("What´s x?: "))
            except ValueError:
                print("x is no an integer...")
            else:
                return x
    def main():
        print(f"x equals to {get_int()}")
    main()
#main5()

#-------------- pass ----------------
#esta keyword nos permite realizar una operación nula, es util
#cuando estamos escribiendo un codigo y definimos funiones que todavia no tienen
#bloques de codigo, le colocamos pass y nos permite ejecutar el progamar y ver si funciona
#en estos ejemplos nos sirve para simplemente no hacer nada cuando el usuario no ingresa
#una entrada correcta, por lo que sigue pidiendo con try entradas validas:

def main6():
    def get_int():
        while True:
            try:
                return int(input("What´s x?: "))
            except ValueError:
                pass
    def main():
        x= get_int()
        print(f"x equals to {x}")
    main()
#main6()

#Explicación de main6():  estamos creando una funcion que pide un entero y lo guarda en x
#esta funcion pide infinitamente al usuario (while) con un try una entero que regresara a x
#en caso de que sea error, pass, no hace nada y repite el while, puesto que el except
#acaba de ejecutar us bloque de codigo y termina su utilidad, pero como hay un while
#vuele a realizar el proceso otra vez.

#Para finalizar el vídeo, el profesor utiliza este código que más adelante explciaremos:
def main7():
    def get_int(prompt):
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                pass
    def main():
        x = get_int("What´s x?: ")
        print(f"x equals to: {x}")
    main()
main7()
#funciona, pero ¿porqué?:
"""
Recuerda los parametros que se usan en los parentesis, en este caso "What´s x es un parametro que ocupa
el lugar de la función get_int(prompt), se "sustituye" en prompt, de ahi en fuera es practicamente el mismo
programa.
"""
#------------- finally ----------
#Es un bloque de código que se ejecuta siempre, ocurra un error o no.
"""
try:
    numero = int(input("Número: "))
    print(10 / numero)
except ValueError:
    print("Eso no es un número")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
finally:
    print("Fin del programa")
"""
#Por ejemplo, si abres un archivo y algo falla a la mitad, 
#finally garantiza que se cierre. Por eso lo vas a ver cuando llegues a archivos, que es un tema posterior del curso.
