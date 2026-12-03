# name = "Umar"
# drink = "coffee"

# print(f"{name} likes {drink.upper()}")
# print(drink[1:4])
# favourite_food = "spagheti"
# print(favourite_food.upper())
# print (favourite_food[0])
# name = "Umar"
# city = "ilorin"

# print (f"My name is {name} and I live in {city}")
# print (city[0:4])
# print (city.upper())
# hi = "   Python Programming   "
# print (hi.strip())
# print (hi.strip().upper())
# print (hi.strip().upper()[0:6])
# print (hi[0])
# print (f"I am learning {hi.strip().upper()[0:6]}")
# def order_drink(drink, size):
#     print("Dispensing " + size + " " + drink)

# order_drink("espresso", "large")
# def greet(name) :
#     print("hello, " + name)

# greet("umar")

# def calculate_total(price, quantity) :
#     result = (price * quantity)
  #     return result
# answer = calculate_total(5 , 3)

# print(answer)

# def check_number(number) :
#     if number > 10 :
#         return "Big"
#     else :
#         return "small"

# print (check_number(8))

# def clean_name(name) :
#     return name
# answer = clean_name("  umar  ")
# print(answer)

# def double_number(number):
#     result = number * 2
#     return result
# answer = double_number(5)
# print(answer)
# def calculate_area(lenght, width) :
#     area = (lenght * width) 
#     return area 
# answer = calculate_area(lenght=8, width=4)
# print(answer)

# def calculate_total(price, quantity) :
#     calculate = price * quantity
#     return calculate
# answer = calculate_total(7, 6)
# print(answer)

# def check_age(age):
#     if age >= 18 :
#         return "Adult"
#     else :
#         return "minor"
# the_age = check_age(15)
# print(the_age)

def check_total(price, quantity) :
    total = price * quantity 

    if total >= 50 :
        return "Expensive"
    else :
        return "Cheap"
total = check_total(10, 6)
print(total)
    
