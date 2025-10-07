def encontrar_maximo(lista):
    maximo = lista[0]  
    
    for numero in lista:
        if numero > maximo:
            maximo = numero  # Actualiza si encuentra un número mayor
    
    return maximo


def encontrar_minimo(lista):
    if not lista:
        return None
    
    minimo = lista[0]
    
    for numero in lista:
        if numero < minimo:
            minimo = numero
    
    return minimo

numeros = [10, 5, 8, 20, 3, -2]
print("Máximo:", encontrar_maximo(numeros))  # 20
print("Mínimo:", encontrar_minimo(numeros))  # -2
print("Máximo lista vacía:", encontrar_maximo([]))  # None
