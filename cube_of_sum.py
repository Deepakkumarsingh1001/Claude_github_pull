def cube_of_sum(a, b):
    return (a + b) ** 3


if __name__ == "__main__":
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    print(f"(a + b)^3 = {cube_of_sum(a, b)}")
