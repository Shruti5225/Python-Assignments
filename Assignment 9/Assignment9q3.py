##################################################################################################
#Problem Statement: Write a program which accepts one number and prints the square of that number
#Input: 5
#Output: 25
##################################################################################################

############################################################################################
# Function : ChkSquare()
#Description: Multiplies a number by itself to get the square of that number
############################################################################################
def ChkSquare(Val):
    Res = 0
    Res = Val*Val
    
    return Res

#############################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for ChkSquare function and displays square of that number
############################################################################################################################
def main():
    
    No1 = int(input("Enter the number to check it's square: "))
    
    Ans = ChkSquare(No1)
    
    print("Square of ", No1, "is", Ans)

if __name__ == "__main__":
    main()
