#######################################################################################################
# Problem Statement: Write a lamba function which accepts three numbers and returns the largest number
######################################################################################################

Largest = lambda A, B, C: A if A > B and A > C else (B if B > C else C)

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    No3 = int(input("Enter third number: "))

    Ans = Largest(No1, No2, No3)

    print("Largest number is:", Ans)

if __name__ == "__main__":
    main()
