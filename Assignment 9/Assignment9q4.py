##################################################################################################
# Problem statement: Write a program that accepts one number and prints the cube of that number
##################################################################################################


############################################################################################
# Function : CubeOf()
#Description: Multiplies a number by itself two times to get the cube of that number
############################################################################################

def CubeOf(Val):
    Result = 0
    Result = Val*Val*Val
    return Result

#############################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for CubeOf function and displays cube of that number
############################################################################################################################

def main():
    
    A = int(input("Enter number to find it's cube: "))
    
    Ans = CubeOf(A)
    
    print("Cuber of",A,"is", Ans)

if __name__ == "__main__":
    main()
