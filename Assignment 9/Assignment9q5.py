##########################################################################################################
# Problem statement: Write a program that accepts one number and checks whether it is divisible by 3 & 5
# Input: 15
# Output: It is divisible by 3 and 5
###########################################################################################################


############################################################################################
# Function : Divisibility()
#Description: Checks if number is divisible by 3 and 5
############################################################################################

def Divisibility(Val):
    
    if (Val % 3 == 0) and (Val % 5 == 0):
        return True
    else:
        return False

#################################################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for Divisiblity() function and displays if the number is divisible 3 & 5
#################################################################################################################################################

def main():
    
    No1 = int(input("Enter the number: "))
    
    Ans = Divisibility(No1)
    
    if Ans == True:
        print("The number is divisible by 3 and 5 ")
    else:
        print("The number is not divisible by 3 and 5 both. Please enter another number")
    
    
if __name__ == "__main__":
    main()
