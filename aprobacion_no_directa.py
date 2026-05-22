temperaturas = [18, 22, 25, 20, 21]
umbral = 20
# Salida esperada= True

def temperatura_media_alta(temperatura:list,umbral:int): # Parametros Formales
    """
    descripcion: calcular promedio de las temperaturas y
        comparar si ese promedio es mayor que el umbral
    parametros:
        temperatura: lista de temperaturas a acumular y promediar
        umbral: valor de comparacion con el promedio de temperatura
    retorno:
        el programa devuelve True si el promedio es mayor al umbral
        y False si no es asi
    """
    suma = 0
    for i in range(len(temperatura)):
        suma += temperatura[i]
    promedio = suma / len(temperatura)
    if promedio > umbral:
        es_mayor = True
    else:
        es_mayor = False
    return es_mayor

resultado = temperatura_media_alta(temperatura=temperaturas,umbral=umbral) # Parametros actuales e Invocacion a la funcion
print(resultado)