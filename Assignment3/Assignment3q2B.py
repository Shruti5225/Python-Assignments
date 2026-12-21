#Write a function that takes parameters and return something

def Add(A,B):
    Res = 0 
    Res = A + B
    return Res

def main():
    var1 = int(input("Enter No 1: "))
    var2 = int(input("Enter No 2: "))
    
    Ans = Add(var1, var2)
    
    print("Addition is: ", Ans)
    
if __name__ == "__main__":
    main()
