#with float
num1 = float(input('Enter Number 1: '))
num2 = float(input('Enter Number 2: '))
operator = input('Enter Operator: ')    

if operator == '+':
    print(f'{num1} {operator} {num2} = amount: {num1+num2:.2f}')
elif operator == '-':
    print(f'{num1} {operator} {num2} = amount: {num1-num2:.2f}')
elif operator == '/':
    print(f'{num1} {operator} {num2} = amount: {num1/num2:.2f}')
elif operator == '*':
    print(f'{num1} {operator} {num2} = amount: {num1*num2:.2f}')

else:
    print('Invalid Operator')
