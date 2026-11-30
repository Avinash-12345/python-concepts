# 01_basics/variables.py
NAME: str = "Ada"
COUNT: int = 3
RATIO: float = 0.75
IS_READY: bool = True


def summarize_state() -> str:
    return f"{NAME}: count={COUNT}, ratio={RATIO}, ready={IS_READY}"


def main() -> None:
    print(summarize_state())


if __name__ == "__main__":
    main()