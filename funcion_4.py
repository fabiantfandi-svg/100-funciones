def contar_vocales():
    texto = "hola mundo"
    Fandino = [c for c in texto if c in "aeiou"]
    return len(Fandino)

if __name__ == "__main__":
    print(contar_vocales())