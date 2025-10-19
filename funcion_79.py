def contar_palabras():
    texto = "esto es una frase corta"
    Torres = texto.split()
    return len(Torres)

if __name__ == "__main__":
    print(contar_palabras())