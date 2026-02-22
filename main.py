def isHappyNumber(x: int) -> bool:

    # Function that checks whether a given integer, x, is considered to be Happy or not
    # https://en.wikipedia.org/wiki/Happy_number

    try:
        x = int(x)
        history = []
        while x != 1:

            total = 0
            for digit in str(x):
                total += int(digit)**2

            x = total
            if total in history:        # Prevents any infinite loops
                return False
            history.append(x)

        return True

    except ValueError:
        print("Error: Expected value of type 'int'.")

def main() -> None:
    print(isHappyNumber("foo"))
    print(isHappyNumber(592))

if __name__ == "__main__":
    main()
