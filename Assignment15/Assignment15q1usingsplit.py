########################################################################################################################################
# Problem Statement: Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number
#######################################################################################################################################

Square = lambda A : A * A


def main():
    
    lst = list(map(int, input("Enter the numbers separated by space:").split()))    # {new learning}
    
    Mlst = list(map(Square,lst))
    
    print("List of sqaures:",Mlst)

if __name__ == "__main__":
    main()
    
    
# Using split() to accept multiple numbers in a single line.
# split() separates the input string wherever a space occurs
# map(int, ...) converts each separated string into an integer
# list() converts the map object into a list of integers
# No need to ask for the list size separately.
#lst = list(map(int, input("Enter numbers separated by spaces: ").split()))
