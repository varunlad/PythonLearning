userInput = int(input('Enter the operation 1. Addition 2. Subtraction 3. Multiplication 4. Division: '))
Input1 = int(input('Enter the first number: '))
Input2 = int(input('Enter the second number: '))
match userInput:
    case 1:
        print('Addition :', Input1 + Input2)
    case 2:
        print('Subtraction :', Input1 - Input2)
    case 3:
        print('Multiplication :', Input1 * Input2)
    case 4:
        print('Division :', Input1 / Input2)
    case _:
        print('Invalid operation selected.')
