########################################################################################################################################
# Problem Statement: Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers
#######################################################################################################################################

ChkEven = lambda A : (A % 2 == 0)

def filterX(Task,Element):
    ans = []
    for i in Element:
        res = Task(i)
        if res == True:
            ans.append(i)
    return ans
            
    
def main():
    
    
    lst = list(map(int,input("Enter the numbers separated by space:").split()))
    
    Flst = list(filterX(ChkEven,lst))
    
    print("List of Even numbers :",Flst)

if __name__ == "__main__":
    main()
