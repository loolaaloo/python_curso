#---------------Debugging-------------------
def  main():
    heigth = int(input("What´s the heigth?: "))
    pyramid(heigth)
def pyramid(n):
    for i in range(n):
        print("#" *(i+1))

if __name__ == "__main__":
    main()

#debubbing significa depurar que a su vez en español significa analizar
#identificar y corregir errores (bugs) en un programa.
#Objetivos: se trata de ejecutar el programa paso a paso
#para identificar errores en el mismo, como lo hacía en vhdl.

#Investigué algo muy interesante que puede ser obvio pero yo no lo sabía:
#cuando usas import, le dices a python que traiga un modulo (archivo .py) con el cual
#con el cual puedes ejecutar todo lo que hay dentro del mismo, son funciones que alguien 
#escribio en otro archivo. Y LO PUEDES HACER CON TUS PROPIOS ARCHIVOS

#Para ello haremos una prueba creando otra carpeta para demostrarlo (saludos.py)

if __name__ == "__main__":
    main()
#