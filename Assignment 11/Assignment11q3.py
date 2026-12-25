#######################################################################################################
# Problem Statement:Write a program which accepts one number and prints the sum of digits.
#Input: 123
#Output: 6
#####################################################################################################



def Sum(Digit):
    Sum = 0
    
    while Digit > 0:
        Sum = Sum + (Digit % 10)
        Digit = Digit // 10
        
    return Sum
    

def main():
    
    No1 = int(input("Enter Number: "))
    
    Ans = Sum(No1)
    
    print("Sum of Digits is:", Ans)

if __name__ == "__main__":
    main()
