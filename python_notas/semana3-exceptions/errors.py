#---------------- Errors -------------------
#si hago un programa y hay un error de sintaxis, evidentemente 
#la terminal desplegara un "SyntaxError"
#Pero hay un caso especial, que en otros ejercicios notamos
#Supongamos que tenemos:
def main1():
    x = int(input("What´s x?: "))
    print(f"x is {x}")
#main1()
#Si el usuario pone un valor que no sea un entero, como un string (Caracteres)
#la terminal marcará un error. "ValueError" y procederá a dar una explicacion del error:
#ValueError: invalid literal for int with base 10: 'cat'
#literal quiere decir algo que fue escrito, (entrada invalida, en español podría entenderse)
#for int, para un entero, en pocas palabras, una entrada invalida para un entero