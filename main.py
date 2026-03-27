from app.calculator import add, subtract

def main():
    print("=== Simple Calculator App ===")
    a = 10
    b = 5

    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print("hello")

if __name__ == "__main__":
    main()