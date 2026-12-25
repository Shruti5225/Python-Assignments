#################################################################################################################
# Problem Statement:Write a program that accepts one number and checks whether it is palindrome or not
#Input:121
#Output:Palindrome
##################################################################################################################

def ChkPalindrome(Value):
    res = 0
    Store = Value
    Digit = 0
    
    while Value > 0:
        Digit = Value % 10
        res = (res * 10) + Digit
        Value = Value // 10
    
    if res == Store:
        return True
    else:
        return False
    
        
        
def main():
    
    No1 = int(input("Enter Number to check if it's Palindrome: "))
    
    Ans = ChkPalindrome(No1)
    
    if Ans == True:
        print("Number is Palindrome")
    else:
        print("Number is not Palindrome") 
   

if __name__ == "__main__":
    main()
