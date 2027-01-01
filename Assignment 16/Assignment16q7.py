############################################################################################################################################################################### 
# Problem Statement: Write a program which contains one function that accept one number from user and returns true if number is divisible by 5 otherwise return false
# Input: 8   Output: False
# Input: 25  Output: True
###############################################################################################################################################################################



def Div(Val):
    if (Val % 5) == 0:
        return True
    else:
        return False

def main():
    
    No1 = int(input("Enter number: "))
        
    Ans = Div(No1)
    print(Ans)
        
        
            
if __name__ == "__main__":
    main()
