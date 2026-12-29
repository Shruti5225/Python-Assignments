#######################################################################################################
#Problem Statement:  Write a lambda function which accepts two numbers and return Addition
######################################################################################################

Addition = lambda A, B : A + B

def main():
    No1 = int(input("Enter first number:"))
    No2 = int(input("Enter second number:")) 
    
    Ans = Addition(No1,No2)
    
    print("Addition is:", Ans)

if __name__ == "__main__":
    main()
