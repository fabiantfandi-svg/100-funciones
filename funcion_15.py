def interseccion():
    a = {1,2,3,4}
    b = {3,4,5,6}
    Torres = a & b
    return list(Torres)

if __name__ == "__main__":
    print(interseccion())