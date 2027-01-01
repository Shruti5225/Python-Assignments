# Problem Statement: Writea program which contains a function named as Add() which accepts two numbers from the user and returns addition of that two numbers
#Input: 11 5 Output: 16

def Add(Val1,Val2):
    sum = 0
    sum = Val1 + Val2
    
    return sum

def main():
    No1 = int(input("Enter number: "))
    No2 = int(input("Enter number: "))
    
    Ans = Add(No1,No2)
    
    [print("Addition is:",Ans)]
        
if __name__ == "__main__":
    main()
