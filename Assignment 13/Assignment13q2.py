################################################################################################
# Problem Statement:Write a program which accepts radius of circle and prints area of circle
##############################################################################################

def CircArea(Radius, PI = 3.14):
    res = 0
    
    res = PI * Radius * Radius
    
    return res

def main():
    
    No1 = int(input("Enter the radius of circle:"))
    
    
    Ans = CircArea(No1)
    
    print("Area of Circle is:", Ans)
    
if __name__ == "__main__":
    main()
