def greet(name: str) -> str:
    return f"Hi, {name}! what the fuck"


def main() -> None:
    name = input("Your name: ").strip() or "world"
    print(greet(name))


if __name__ == "__main__":
    main()
