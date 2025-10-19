def pares_cuadrados():
    Fabian = [(x, x**2) for x in range(6)]
    return Fabian

if __name__ == "__main__":
    print(pares_cuadrados())