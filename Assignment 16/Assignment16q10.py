#########################################################################################################
# Problem Statement: Write a program which accepts name from user and display length of its name
# Input: Marvellous Output: 10
#########################################################################################################


def Chklen(A):
    return len(A)

def main():
    
    name = input("Enter name: ")
        
    Ans = Chklen(name)
    
    print("Length of",name,":",Ans)
   
         
if __name__ == "__main__":
    main()
    
