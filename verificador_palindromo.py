def es_palindromo(texto):
    texto = str(texto)
    texto = texto.replace(" ", "").lower()
    texto_invertido = texto[::-1]
    if texto == texto_invertido:
        return True
    else:
        return False
    
    print(es_palindromo("ana"))                # ✅ True
print(es_palindromo("Hola"))               # ❌ False
print(es_palindromo("Anita lava la tina")) # ✅ True
print(es_palindromo(121))                  # ✅ True
print(es_palindromo(123))      