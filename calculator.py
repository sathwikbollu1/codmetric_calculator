def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    return x / y


def get_number(prompt):
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError:
            print(f"Invalid number: '{value}'. Please enter a valid numeric value.")


def get_operation():
    operations = {
        '1': ('addition', add),
        '2': ('subtraction', subtract),
        '3': ('multiplication', multiply),
        '4': ('division', divide),
        'q': ('quit', None)
    }

    print('\nChoose an operation:')
    print('1) Add')
    print('2) Subtract')
    print('3) Multiply')
    print('4) Divide')
    print("q) Quit")

    while True:
        choice = input('Enter your choice: ').strip().lower()
        if choice in operations:
            return operations[choice]
        print(f"Invalid choice: '{choice}'. Please select 1, 2, 3, 4, or q.")


def main():
    print('Simple Calculator')
    print('Enter numbers and choose an operation. Type q to quit.')

    while True:
        name, operation = get_operation()
        if operation is None:
            print('Exiting calculator. Goodbye!')
            break

        num1 = get_number('Enter the first number: ')
        num2 = get_number('Enter the second number: ')

        try:
            result = operation(num1, num2)
        except ZeroDivisionError:
            print('Error: Division by zero is not allowed.')
            continue
        except Exception as exc:
            print(f'An unexpected error occurred: {exc}')
            continue

        print(f'Result of {name} between {num1} and {num2} is: {result}')


if __name__ == '__main__':
    main()
