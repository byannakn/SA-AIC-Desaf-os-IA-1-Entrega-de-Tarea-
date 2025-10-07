def remove_duplicates(lista):
    conjunto_unico=set(lista)
    lista_sin_duplicados = list(conjunto_unico)
    return lista_sin_duplicados

print(remove_duplicates([1,2,3,3,4,5,5,6]))

