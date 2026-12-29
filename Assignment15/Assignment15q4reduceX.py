########################################################################################################################################
# Problem Statement: Write a lambda function using reduce() which accepts a list of numbers and returns the addition of numbers
#######################################################################################################################################


Add = lambda A, B : A + B

def reduceX(Task, element):
    Result = 0
    
    for i in element:
        Result = Task(Result,i)
    return Result
        

def main():
    lst = []
    No1 = int(input("Enter the size of your list:"))
        
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
        
    Rlst = (reduceX(Add,lst))
    
    print("Addition is:", Rlst)


if __name__ == "__main__":
    main()

