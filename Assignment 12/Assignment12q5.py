################################################################################################################
# Problem Statement:Write a program that accepts one number and prints that many numbers in reverse order
#Input: 5
#Output: 5 4 3 2 1
################################################################################################################

def RevNum(Val):
    lst = []
    
    for i in range(Val, 0, -1):
        lst.append(i)
    return lst

def main():
    
    No1 = int(input("Enter number:"))
    
    Ans = RevNum(No1)
    
    print("Reverse Numbers from",No1,"are:",*Ans)
    
if __name__ == "__main__":
    main()
