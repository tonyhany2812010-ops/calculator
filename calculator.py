print('welcome to my calculator')
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
relation = input("Choose the mathematical relation: ")
if relation == '+':
    result = (num1 + num2)
elif relation == '-':
    result = (num1 - num2)
elif relation == '/':
    result = (num1 / num2)
elif relation == '*':
    result = (num1 * num2)
else:
    print("Invalid mathematical operation")
 
print('the result is: ',result)