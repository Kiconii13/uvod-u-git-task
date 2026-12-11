def saberi(a, b):
    return a + b


def oduzmi(a, b):
    return a - b


def pomnozi(a, b):
    return a * b


def main():
    a = 12
    b = 5
    print("Kalkulator")
    print(f"{a} + {b} = {saberi(a, b)}")
    print(f"{a} - {b} = {oduzmi(a, b)}")
    print(f"{a} * {b} = {pomnozi(a, b)}")


if __name__ == "__main__":
    main()
