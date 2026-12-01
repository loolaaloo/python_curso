#----------- try/except -----------
#Try es una keyword (recuerda que junto a for, while, def, if...)
#Try define un bloque de código que python (el interprete), intentará ejecutar
#pero que puede generar una excepción, si ocurre un error python detiene su ejecución
#y transfiere el control al bloque except, para manejar el error de forma controlada.
#Esto evita que el programa se detenga abruptamente.

#Ejemplo:
def main():
    try:
        x = int(input("What´s x?: "))
        print(f"s is equal to: {x}")
    except ValueError:
        
main()