def pares():
    Torres = [x for x in range(16) if x % 2 == 0]
    return Torres

if __name__ == "__main__":
    print(pares())