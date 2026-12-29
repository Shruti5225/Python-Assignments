#######################################################################################################
# Problem Statement: Write a lambda function that accepts two numbers and return the minimum number
######################################################################################################

Minimum = lambda A,B : A > B

def main():
    No1 = int(input("Enter first number:"))
    No2 = int(input("Enter second number:")) 

    Ans = Minimum(No1,No2)
    
    if Ans == True:
        print("Minimum is: ",No2)
    else:
        print("Minimum is: ",No1)
        

if __name__ == "__main__":
    main()
