#########################################################################################################################################################
# Problem Statement: Write a lambda function using filter() which accepts the list of numbers and returns a list of numbers divisible by both 3 and 5
#########################################################################################################################################################

Divi = lambda A : (A % 3 == 0) and (A % 5 == 0) 

def main():
    lst = []
    No1 = int(input("Enter the size of your list:"))
        
    print("Enter the numbers:")
    for i in range(No1):
        No2 =int(input())
        lst.append(No2)
        
    Rlst = list(filter(Divi,lst))
    
    print("List of numbers divisible by both 3 and 5 is:", Rlst)


if __name__ == "__main__":
    main()


