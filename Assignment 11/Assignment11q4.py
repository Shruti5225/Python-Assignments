#########################################################################################################
# Problem Statement:Write a program which accepts one number and prints reverse of that number
#Input:123
#Output:321
########################################################################################################

def Reverse(Number):
    Lst = []
    res = 0
    
    while Number > 0:
        res = Number % 10 
        Lst.append(res)
        Number = Number // 10
    return Lst

def main():
    
    No1 = int(input("Enter Number: "))
        
    Ans = Reverse(No1)
        
    print("Reverse number is:", *Ans, sep="")  # * as unpacking operator # sep is a parameter of the print() function.
    # sep controls separation between values [New Learning]

if __name__ == "__main__":
    main()
