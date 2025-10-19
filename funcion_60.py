def numeros_texto():
    Fandino = [str(x) for x in range(5)]
    return "-".join(Fandino)

if __name__ == "__main__":
    print(numeros_texto())