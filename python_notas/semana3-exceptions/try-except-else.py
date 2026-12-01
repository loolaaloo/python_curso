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
    else:       #en caso de que todo haya salido bien, entonces haz esto:
        print(f"x is equal to: {x}")
main2()