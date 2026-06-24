def greet(name: str) -> str:
    return f"Hello, {name}! This is the master branch conflict version."


def main() -> None:
    name = input("Your name: ").strip() or "world"
    print(greet(name))


if __name__ == "__main__":
    main()
