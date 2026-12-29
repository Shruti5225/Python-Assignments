######################################################################################################
# Problem Statement: Write a function which accepts three numbers and returns the largest number
#######################################################################################################

def Largest(No1, No2, No3):
    if No1 >= No2 and No1 >= No3:
        return No1
    elif No2 >= No1 and No2 >= No3:
            return No2
    else:
        return No3
    
def main():
    
    Val1 = int(input("Enter First Number: "))  
    Val2 = int(input("Enter second Number: "))
    Val3 = int(input("Enter third Number: "))  
    
    Ans = Largest(Val1,Val2,Val3)
    
    print("Largest Value:",Ans)
    
if __name__ == "__main__":
    main()

        
        
