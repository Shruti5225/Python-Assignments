###########################################################################################################
#Problem Statement:Write a program which accepts one number and checks whether it's prime or not
#Input: 11
#Output: Prime Number
#############################################################################################################

def ChkPrime(Val):
    
    for i in range(2, Val):
        if( Val % i == 0):
            return False
        
    return True

def main():
    
    No1 = int(input("Enter number to check if it's prime:"))
    
    Ans = ChkPrime(No1)
    
    if (Ans == True):
        print("Number is Prime")
    else:
        print("Number is not Prime")

if __name__ == "__main__":
    main()
