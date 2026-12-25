#######################################################################################################
# Problem Statement: Write a program which accepts one number and prints binary equivalent
#######################################################################################################

def Binary(Val):
    res = 0
    rem = 0
    i = 1

    while Val > 0:
        rem = Val % 2
        res = res + (rem * i)
        Val = Val // 2
        i = i * 10

    return res


def main():

    No1 = int(input("Enter number: "))

    Ans = Binary(No1)

    print("Binary equivalent of", No1, "is:", Ans)


if __name__ == "__main__":
    main()
