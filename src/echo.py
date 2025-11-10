import sys

def main():
    if len(sys.argv) > 1:
        name = sys.argv[1]
        print(f"Hello, {name}!")
    else:
        print("Usage: python src/echo.py <your_name>")

if __name__ == "__main__":
    main()
