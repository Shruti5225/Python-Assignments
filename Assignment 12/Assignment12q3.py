#########################################################################################################################
# Problem Statement:Write a program that accepts two numbers and prints Addition, Subtraction, Multiplication, Division
#########################################################################################################################

def Addition(A,B):
    res = 0
    res = A + B
    return res

def Subtraction(A,B):
    res = 0
    res = A - B
    return res

def Multiplication(A,B):
    res = 0
    res = A * B
    return res

def Division(A,B):
    res = 0
    if B == 0:
        return False
    
    res = A / B
    
    return res

def main():
    
    No1 = int(input("Enter first number:"))
    No2 = int(input("Enter second number:"))
    
    Ans = Addition(No1,No2)
    print("Addition is:", Ans)
    
    Ans = Subtraction(No1,No2)
    print("Subtraction is:", Ans)
    
    Ans = Multiplication(No1,No2)
    print("Multiplication is:", Ans)
    
    Ans = Division(No1,No2)
    if Ans == False:
        print("Division is not possible")
    else:
        print("Division is:", Ans)
    
if __name__ == "__main__":
    main()
        
