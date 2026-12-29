##########################################################################################################
# Problem Statement: Write a lambda function that accepts one number and return the square of that number
##########################################################################################################


chkSquare = lambda A : A * A

def main():
    No1 = int(input("Enter number to get it's square: "))
    Ans = chkSquare(No1)
    
    print("Square is: ",Ans)
    
if __name__ == "__main__":
    main()
    
