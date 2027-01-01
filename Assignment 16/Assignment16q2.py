#Problem Statement: Write a program which contains one function named as ChkNum() which accept one parameter as number. If number is even then it should display "Even Number" otherwise display "Odd Number" on console
#Input: 11  Output: Odd number
#Input: 12  Output: Even Number


def ChkNum(Val):
    if (Val % 2) == 0:
        return True
    else:
        return False
    
def main():
    No1 = int(input("Enter number: "))
    
    Ans = ChkNum(No1)
    
    if Ans == True:
        print("Even Number")
    else:
        print("Odd Number")
        
if __name__ == "__main__":
    main()
