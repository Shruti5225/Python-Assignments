##########################################################################################################################################
# Problem Statement: Write a program which accepts a number from user and checks whether that number is positive, negative or zero
# Input: 11     Output: positive number
# Input: -8     Output: negative number
# Input: 0      Output: zero
############################################################################################################################################



def ChkNum(Val):
    if Val < 0:
        print("Negative Number")
    elif Val > 0:
        print("Positive Number")
    else:
        print("Zero")


def main():
    
    No1 = int(input("Enter number: "))
    
    ChkNum(No1)
    
    
        
if __name__ == "__main__":
    main()
