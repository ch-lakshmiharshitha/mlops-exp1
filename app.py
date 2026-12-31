def add(a, b):
    return a + b

def safe_divide(a, b):
    if b == 0:
        raise ValueError("b must not be zero")
    return a / b

def multiply(a, b):
    return a * b

if __name__ == "__main__":
    print(multiply(3, 4))