def contar_mayores():
    Fandino = [1,5,7,9,2]
    return len([x for x in Fandino if x > 5])

if __name__ == "__main__":
    print(contar_mayores())