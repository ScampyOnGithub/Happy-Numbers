def isHappyNumber(x):

    # Function that checks whether a given integer, x, is considered to be Happy or Sad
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

    
print(isHappyNumber("Beans"))
print(isHappyNumber(592))
