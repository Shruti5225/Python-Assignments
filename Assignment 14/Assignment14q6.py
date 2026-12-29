#########################################################################################################################
# Problem Statement: Write a lambda function which accepts one number and returns True if number is odd otherwise False
#########################################################################################################################

ChkOdd =  lambda A : (A % 2 != 0)

def main():
    No1 = int(input("Enter number:"))
    
    Ans = ChkOdd(No1)
    
    print(Ans)
    
if __name__ == "__main__":
    main()
