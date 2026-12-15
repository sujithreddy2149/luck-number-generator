
import random

print("Welcome to Lucky Number Generator")

name = input("Enter your name: ")


lucky_number = random.randint(1, 100)

print("\nHello", name)
print("Your lucky number is:", lucky_number)

if lucky_number > 70:
    print("You are very lucky today!")
elif lucky_number > 40:
    print("You have good luck today!")
else:
    print("Better luck next time!")

print("Thank you for using Lucky Number Generator")

