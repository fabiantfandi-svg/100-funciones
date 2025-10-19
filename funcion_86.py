def cuadrados():
    David = {x: x*x for x in range(1, 10)}
    return David

if __name__ == "__main__":
    print(cuadrados())