########################################################################################################################################
# Problem Statement: Write a lambda function using reduce() which accepts a list of numbers and return the maximum element
#######################################################################################################################################



def ChkMax(A, B):
    if A >= B:
        return A
    else:
        return B
    
    
def reduceX(Task, element):
    Result = 0
    
    for i in element:
        Result = Task(Result,i)
    return Result

def main():
    
    lst = list(map(int,input("Enter the numbers separated by space: ").split()))
        
    Rlst = (reduceX(ChkMax,lst))
    
    print("Maximum is:", Rlst)


if __name__ == "__main__":
    main()
