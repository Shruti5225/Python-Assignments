#############################################################################################################
#Problem Statement: Write a program that accepts a number and prints the sum of first N natural numbers
#Input: 5
#Output: 15
#############################################################################################################

######################################################################################################
# Function : SumOf()
#Description: Returns Sum of n natural numbers
#####################################################################################################
def SumOf(Val):
    res = 0
    
    for i in range(Val + 1):
        res = res + i
         
    return res

#################################################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for SumOf() function and displays the sum of first n natural numbers
################################################################################################################################################
def main():
    
    No1 = int(input("Enter the number:"))
    
    Ans = SumOf(No1)
    
    print("The Sum of First",No1,"Natural numbers is:", Ans)
    
    

if __name__ == "__main__":
    main()
