def print_pyramid(height: int = 5) -> None:
    for i in range(1, height + 1):
        spaces = " " * (height - i)
        blocks = "*" * (2 * i - 1)
        print(spaces + blocks)


if 1>0:
    print("1 is greater than 0")
if 1<0:
    print("1 is not greater than 0")


if __name__ == "__main__":
    raw = input("How tall should the pyramid be? ")
    try:
        height = int(raw)
        if height <= 0:
            raise ValueError()
    except ValueError:
        print("Please enter a positive whole number (e.g., 5).")
    else:
        print_pyramid(height)

