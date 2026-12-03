# numbers = [2, 5, 8, 11, 14]
# for u in numbers :
#     if u > 7 :
#         print(u)

# numbers = [2, 5, 8, 11, 14, 3, 20]
# count = 0
# for e in numbers:
#         count += 1
# print(count)

# numbers = [2, 5, 8, 11]
# total = 0
# for numbers in numbers : 
#     total = numbers + total

# print(total)

# for i in range (2, 12, 2) :
#     print(i)

# numbers = [4, 7, 2, 9, 12, 5, 20]
# largest = max(numbers)

# print(largest)  
# numbers = [4, 7, 2, 9, 12, 5, 20] 
# numbers.sort()
# print(numbers[-1])

# numbers = [4, 7, 2, 9, 12, 5, 20]

# largest = numbers[0]

# for number in numbers:
#     if number > largest:
#         largest = number

# print(largest)





# numbers = [7, 8, 9, 12, 45, 67, 89]
# biggest = numbers[0]

# for big in numbers :
#     if big < biggest :
#         biggest = big

# print(biggest)




# total = 0
# numbers = []
# for i in range(5) :
#     number = int(input("enter number : "))
#     total = total + number
#     numbers.append(number)
# print(total)
# small = min(numbers)
# print(small)

# name = input("waht is your name")
# age = int(input("what is your age"))
# print (f"Hello {name}! You are {age} years old.")

# secret_number = 15
# guess = int(input("guess the secret number"))
# while guess != secret_number:
#     print("wrong, try again")
#     guess = int(input("guess the secret number"))
# else :
#     print("correct")




# secret_password = "umare"
# password = input("enter password: ")
# while password != secret_password:
#     print("wrong, try again")
#     password = input("enter password: ")
# else:
#     print("correct")


# total = 0
# for i in range (5):
#     numbers = int(input("enter number: "))
#     total = total + numbers 

# print(total)
    

# word = "abc"

# result = map(lambda letter: letter.upper(), word)

# print((result))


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










