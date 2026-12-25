#########################################################################################
# Problem Statement:Write a program which accepts one number and prints its factors
#Input: 12
#Output: 1 2 3 4 6 12
########################################################################################

def Factors(Val):
    Lst = []
    
    for i in range(1,Val + 1):
        if Val % i == 0:
            Lst.append(i)
    return Lst

def main():
    
    No1 = int(input("Enter Number: "))
    
    Ans = Factors(No1)
    
    print("Factors of",No1,"are: ",*Ans)

if __name__ == "__main__":
    main()
