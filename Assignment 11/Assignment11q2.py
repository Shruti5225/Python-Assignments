#################################################################################################################
#Problem Statement:Write a program that accepts one numbers and prints count of digits in that number
#Input:7521
#Output: 4
#################################################################################################################


def ChkDigit(Val):
    
    iCnt = 0
    if Val == 0:
        return 1
    while Val > 0:
        Val = Val // 10
        iCnt = iCnt + 1
        
    return iCnt

def main():
    
    
    No1 = int(input("Enter Number:"))
    
    Ans = ChkDigit(No1)
    
    print("Number of digits in",No1, "are:", Ans)

if __name__ == "__main__":
    main()
