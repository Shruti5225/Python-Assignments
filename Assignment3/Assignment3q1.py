# write a function to accept two numbers from user and return their multiplication

def Multiplication(No1,No2):
    Result = 0
    Result = No1* No2
    return Result

def main():
    Val1 = int(input("Enter First No:"))
    Val2 = int(input("Enter Second No: "))
    
    Ans = Multiplication(Val1,Val2)
    print("Multiplication is: ",Ans)
    
if __name__ == "__main__":
    main()
    
