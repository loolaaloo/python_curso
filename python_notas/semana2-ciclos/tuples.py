#--------------- Tuples -----------------

#Una tupla es una colección ordenada e inmutalbe de elementos.
#Una vez creada no se puede cambiar, añadir ni eliminar sus elementos.
#Mantienen su posición como en listas y diccionarios (0,1,2,3...)
#Puedes guardar, str, int, bool, float, etc
def tuples():
    coordenadas = (5,-10)
    print(coordenadas[0]) #"5"
#se usan como clave de diccionario tupla[2(posicion)] = 0 
#maracría error porque no les puedes cambiar su valor.
#TRUCO ÚTIL:
    x, y = (1,-10)
    #en lugar de :
    coordenadas1 = (1,-10)
    x, y = coordenadas1 #IMPORTANTE
    print(x,y)
tuples()