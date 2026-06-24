def greet(name: str) -> str:
    return f"Hi, {name}! 我是支线version2修改的东西"


def main() -> None:
    name = input("Your name: ").strip() or "world"
    print(greet(name))


if __name__ == "__main__":
    main()
