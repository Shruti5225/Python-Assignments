##################################################################################################################
# Problem Statement:Write a program that accepts one number and prints that many numbers starting from 1
#Input:5
#Output: 1 2 3 4 5
##################################################################################################################

def Numbers(Val):
    lst = []
    
    for i in range(1,Val+1):
        lst.append(i)
    return lst

def main():
    
    No1 = int(input("Enter number:"))
    
    Ans = Numbers(No1)
    
    print("Numbers till",No1,"are:",*Ans)
    
if __name__ == "__main__":
    main()
