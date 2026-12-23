##################################################################################################
#Problem Statement: Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number
#Input: 10 20
#Output: 20 is greater
##################################################################################################

############################################################################################
# Function : ChkGreater()
#Description: Compares both numbers and returns the greater one
############################################################################################


def ChkGreater(No1, No2):
    if No1 > No2:
        return No1
    else:
        return No2


#############################################################################################################################
# Function name: main()
# Description: Main function. Takes two numbers as input and makes call for ChkGreater function and displays greater number
############################################################################################################################


def main():
    
    Val1 = int(input("Enter First No: "))
    Val2= int(input("Enter Second No: "))
    
    Ans = ChkGreater(Val1, Val2)
    
    print(Ans,"is greater")
    
    

if __name__ == "__main__":
    main()
