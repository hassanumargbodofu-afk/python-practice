def calculate(num1, operator, num2):
    if operator == "+" :
        return num1 + num2
    elif operator == "-" :
        return num1 - num2
    elif operator == "*" :
        return num1 * num2
    elif operator == "/" :
        return num1 / num2
num1 = int(input("Enter number: "))
operator = input("Enter operator: ")
num2 = int(input("Enter second number: "))
result = calculate(num1, operator, num2)
print(result)
