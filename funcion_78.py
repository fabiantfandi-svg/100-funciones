def factorial(n=5):
    r = 1
    David = n
    for i in range(1, David+1):
        r *= i
    return r

if __name__ == "__main__":
    print(factorial())