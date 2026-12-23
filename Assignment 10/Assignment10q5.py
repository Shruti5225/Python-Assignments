##########################################################################################################
#Write a program which accepts one number and prints all odd numbers till that number
#Input: 11
#Output: 1 3 5 7 9 11
########################################################################################################

######################################################################################################
# Function : DispOdd()
#Description: Returns odd numbers till n(parameter)
#####################################################################################################
def DispOdd(Val):
    
    Lst = []
    
    for i in range(1,Val + 1):
        if (i % 2 != 0):
            Lst.append(i)
    
    return Lst
            
#################################################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for DispOdd() function and displays the odd numbers till n
#################################################################################################################################################
def main():
    
    No1 = int(input("Enter Number:"))
    
    Ans = DispOdd(No1)
    print("All the odd numbers till",No1,"are: ", *Ans)

if __name__ == "__main__":
    main()
