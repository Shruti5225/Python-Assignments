###########################################################################################################################
#Problem Statement:Write a program which accepts one number and checks whether it is a perfect number or not
#Input: 6
#Output: perfect number
########################################################################################################################

def Perfect(Val):
    res = 0
    Lst = []
    
    for i in range(1, Val):
        if Val % i == 0:
            Lst.append(i)
    for i in Lst:
        res = res + i
    if res == Val:
        return True
    else: 
        return False       

def main():
    
    No1 = int(input("Enter number: "))
    
    Ans = Perfect(No1)
    
    if Ans == True:
        print("The number is Perfect")
    else:
        print("Number is not Perfect")

if __name__ == "__main__":
    main()
