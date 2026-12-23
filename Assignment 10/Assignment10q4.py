############################################################################################################
#Problem Statement: Write a program which accepts one number and prints all even numbers till that number
#Input: 10
#Output: 2 4 6 8 10
#############################################################################################################

######################################################################################################
# Function : DispEven()
#Description: Returns even numbers till n(parameter)
#####################################################################################################

def DispEven(Val):
    
    Lst = []
    
    for i in range(1,Val + 1):
        if (i % 2 == 0):
            Lst.append(i)
    
    return Lst
            
#################################################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for DispEven() function and displays the even numbers till n
################################################################################################################################################
def main():
    
    No1 = int(input("Enter Number:"))
    
    Ans = DispEven(No1)
    print("All the even numbers till",No1,"are: ", *Ans)

if __name__ == "__main__":
    main()
