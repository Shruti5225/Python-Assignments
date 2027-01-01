####################################################################################################################
# Problem Statement: Write a program which accepts a number from user and print that number of "*" on screen
# Input: 5     Output: * * * * * 
####################################################################################################################


def Display(Val):
    for i in range(Val):
        print("*",end=" ")
        
        
def main():
    
    No1 = int(input("Enter number: "))
        
    Display(No1)
   
         
if __name__ == "__main__":
    main()
