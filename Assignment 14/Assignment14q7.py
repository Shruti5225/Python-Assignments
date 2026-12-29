##########################################################################################################
# Problem Statement: Write a lambda function which accepts one number and returns True if divisible by 5
##########################################################################################################

DivByFive = lambda A : (A % 5 == 0)

def main():
    No1 = int(input("Enter number:"))
    
    Ans = DivByFive(No1)
    
    print(Ans)
    
if __name__ == "__main__":
    main()
