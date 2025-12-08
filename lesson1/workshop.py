#Task 1
age = 18
price = 99.99
name = "Marek"

print(type(age))
print(type(price))
print(type(name))


#Task2
a = 15
b = 4

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b) #15/4 -> 4 4 4 3
print(9 % 2) #-> 2 2 2 2 1
print(8 % 2) #-> 2 2 2 2 0


#Task3
x = 10

print(x > 5)
print(x <= 10)
print(x != 7)


#Task4
temperature = 22

print(temperature > 20 and temperature < 30)
print(temperature < 0 or temperature > 35)


#Task5
a = 12
b = 5

result = a % b

print(result == 2 or result >= 3)




#Check if number is even or odd
# number = int(input("Provide number to check")) #Everything what user provides is string
# result = number % 2 #Result=0 for even, Result=1 for odd
# print("Number is even {}".format(result == 0))
# print("Number is odd {}".format(result == 1))


#Tickets for cinema
ticket_price = 35
mininum_age = 16

age = int(input("How old are you?"))
money = int(input("How much money do you have?"))
result = age >= mininum_age and money >= ticket_price
print("You can watch the film {}".format(result))