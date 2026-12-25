#######################################################################################################
#Problem Statement: Write a program which accepts marks and displays grade.
#Condition Example:
#>= 75: Distinction
#>= 60: First Class
#>= 50: Second Class
#< 50: FAIL
########################################################################################################

def DispGrade(Val):
    if Val >= 75:
        print("Distinction")
    elif Val >= 60:
        print("First Class")
    elif Val >= 50:
        print("Second Class")
    elif Val < 50:
        print("FAIL")
def main():
    
    No1 = int(input("Enter marks: "))
    
    DispGrade(No1)
    
if __name__ == "__main__":
    main()
