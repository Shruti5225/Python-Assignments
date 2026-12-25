###############################################################################################
#Problem Statement:Write a code that accepts length and width of rectangle and prints area
#############################################################################################

def RectArea(len, wid):
    res = 0
    
    res = len*wid
    
    return res

def main():
    
    No1 = int(input("Enter the length of rectangle:"))
    No2 = int(input("Enter the width of rectangle:"))
    
    Ans = RectArea(No1, No2)
    
    print("Area of rectangle is:", Ans)
    
if __name__ == "__main__":
    main()
