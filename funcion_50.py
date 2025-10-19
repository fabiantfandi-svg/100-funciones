def unir_diccionarios():
    a = {'x':1,'y':2}
    b = {'y':3,'z':4}
    David = a.copy()
    David.update(b)
    return David

if __name__ == "__main__":
    print(unir_diccionarios())