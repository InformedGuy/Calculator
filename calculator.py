# The program prompts the user for two numbers and a mathematical operation
# Perform the operation based on the user's input and print the result

def main():
    while True:
        command = input("Enter 'q' to quit, any other key to continue: ")

        if command == "q":
            break

        try:
            first_number = int(input("First number: "))
            second_number = int(input("Second number: "))
        except ValueError:
            print("Enter a valid number!\n")
            continue

        symbol = input("Enter symbol: ")

        print(calculate(first_number, second_number, symbol))
        print()


def calculate(first_number, second_number, symbol):
    match symbol:
        case "+":
            return first_number + second_number
        case "-":
            return first_number - second_number
        case "*":
            return first_number * second_number
        case "/":
            # Avoid zero division errors
            if second_number != 0:
                return first_number / second_number
            else:
                return "Cannot divide a number by zero!"
        case _:
            return "Invalid symbol!"
        

if __name__ == "__main__":
    main()
