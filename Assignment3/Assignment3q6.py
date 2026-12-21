# Write a program to display:
#Data type
#Memory Address
#Size in bytes of a variable entered by user

from sys import getsizeof

def Display(Value):
    print("Datatype is:",type(Value))
    print("Memory Address is:",id(Value))
    print("Size in bytes is:",getsizeof(Value))
    
def main():
    
    var = input("Enetr the value:")
    Display(var)
    
if __name__ == "__main__":
    main()
    
    
