#######################################################################################
#Problem Statement: Write a program which accepts one number and prints factorial of that number
#Input: 5
#Output: 120
#######################################################################################

######################################################################################################
# Function : Factorial()
#Description: Returns factorial of n(paramter)
#####################################################################################################

def Factorial(Val):
    res = 1
    
    for i in range(Val, 0, -1):
        res = res * i
    return res

#################################################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for Fsctorial() function and displays the factorial n number
################################################################################################################################################

def main():
    
    Var1 = int(input("Enter Number: "))
    
    Ans = Factorial(Var1)
    
    print("Factorial is: ",Ans)

if __name__ == "__main__":
    main()
