##########################################################################################################################################################
# Problem Statement: Write a lambda function using filter() which accepts the list of strings and returns a list of strings having length greater than 5
##########################################################################################################################################################

ChkString = lambda A : len(A) >= 5

def main():
    lst = list(input("Enter the strings:").split())
    
    Flst = list(filter(ChkString,lst))
    
    print(Flst)

if __name__ == "__main__":
    main()
