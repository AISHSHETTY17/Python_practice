#Check whether a number is Positive, Negative, or Zero.

num = int(input("Enter a number: "))

if num > 0:
    print("The positive number")
elif num < 0:
    print("The negative number")
else:
    print("Zero")

#Check whether a number is Even or Odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("It is even number")
else:
    print("It is odd number")

#Find the largest of two numbers.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("First number is largest")
elif b > a:
    print("Second number is largest")
else:
    print("Both numbers are equal")

#Find the largest of three numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("First number is largest")
elif b > a and b > c:
    print("Second number is largest")
elif c > a and c > b:
    print("Third number is largest")
else:
    print("Two or more numbers are equal or tied for largest")

#Check whether a person is eligible to vote.

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")