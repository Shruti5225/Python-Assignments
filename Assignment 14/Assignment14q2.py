###########################################################################################################
#Problem Statement:  Write a lambda function that accepts one number and returns the cube of that number
###########################################################################################################

chkCube = lambda A : A ** 3

def main():
    No1 = int(input("Enter number to get it's cube: "))
    Ans = chkCube(No1)
    
    print("Cube is: ",Ans)
    
if __name__ == "__main__":
    main()
    
