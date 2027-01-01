#########################################################################################################
# Problem Statement: Write a program which accepts name from user and display length of its name
# Input: Marvellous Output: 10
#########################################################################################################


def ChklenX(A):
    Count = 0
    for i in A:
        Count = Count + 1
    return Count
    

def main():
    
    name = input("Enter name: ")
        
    Ans = ChklenX(name)
    
    print("Length of",name,":",Ans)
   
         
if __name__ == "__main__":
    main()
    
