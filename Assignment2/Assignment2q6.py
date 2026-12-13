# write a program that accepts two numbers from user and print Addition, Subtraction, Multiplication and Division

No1 = int(input("Enter First Number: "))
No2 = int(input("Enter Second Number: "))

print("Addition is: ", No1+No2)
print("Subtraction is: ", No1-No2)
print("Multiplication is: ", No1* No2)

if(No2 != 0):
    print("Division is: ", No1/No2)
else:
    print("Division is not possible with 0. Please try another number")
