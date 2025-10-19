def claves_como_texto():
    d = {'a':1,'b':2,'c':3}
    David = ",".join(d.keys())
    return David

if __name__ == "__main__":
    print(claves_como_texto())