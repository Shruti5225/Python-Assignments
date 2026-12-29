#######################################################################################################
# Problem Statement: Write a lambda function that accepts two numbers and return the maximum number
######################################################################################################

Maximum = lambda A,B : A > B

def main():
    No1 = int(input("Enter first number:"))
    No2 = int(input("Enter second number:")) 

    Ans = Maximum(No1,No2)
    
    if Ans == True:
        print("Maximum is: ",No1)
    else:
        print("Maximum is: ",No2)
        

if __name__ == "__main__":
    main()
