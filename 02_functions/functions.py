# 02_functions/functions.py

def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


def format_result(label: str, value: int, note: str = "") -> str:
    if note: return f"{label}: {value} {note}"
    return f"{label}: {value}"


def main() -> None:
    sum_val = add(4, 4)
    prod_val = multiply(4, 6)
    print(format_result("Avinash", sum_val, "Years of experience"))
    print(format_result("Full stack enginner", prod_val))


if __name__ == "__main__":
    main()