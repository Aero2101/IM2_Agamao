#basic code
num1 = int(input('Enter Number 1: '))
num2 = int(input('Enter Number 2: '))
operator = input('Enter Operator: ')    

if operator == '+':
    print(f'{num1} {operator} {num2} = {num1+num2}')
elif operator == '-':
    print(f'{num1} {operator} {num2} = {num1-num2}')
elif operator == '/':
    print(f'{num1} {operator} {num2} = {num1/num2}')
elif operator == '*':
    print(f'{num1} {operator} {num2} = {num1*num2}')

else:
    print('Invalid Operator')
