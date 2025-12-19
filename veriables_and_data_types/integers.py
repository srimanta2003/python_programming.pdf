def main():
    a = 42
    b = -7
    large = 10**50

    print("a + b =", a + b)
    print("a - b =", a - b)
    print("a * b =", a * b)
    print("a ** 3 =", a ** 3)
    print("large has", large.bit_length(), "bits")

    print("7 / 2 =", 7 / 2)
    print("7 // 2 =", 7 // 2)
    print("7 % 2 =", 7 % 2)

    print("pow(3, 100, 50) =", pow(3, 100, 50))

    x = 0b1101
    y = 0b0110
    print("x =", x, "y =", y)
    print("x & y =", x & y)
    print("x | y =", x | y)
    print("x ^ y =", x ^ y)
    print("~x =", ~x)
    print("x << 2 =", x << 2)
    print("x >> 1 =", x >> 1)

    print("int('123') =", int("123"))
    print("int(3.9) =", int(3.9))
    print("int(True) =", int(True))
    print("int('101', 2) =", int('101', 2))

    n = 255
    print("bin(n) =", bin(n))
    print("oct(n) =", oct(n))
    print("hex(n) =", hex(n))
    print(f"formatted: {n:#06x}")

    print("n.bit_length() =", n.bit_length())
    try:
        print("n.bit_count() =", n.bit_count())
    except AttributeError:
        print("bit_count() not available on this Python version")

if __name__ == "__main__":
    main()
