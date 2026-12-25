##############################################################################################################
# Problem Statement:Write a program which accepts one character and checks whether it is vowel or consonant
#Input:a
#Output:vowel
#################################################################################################################

def ChkChar(A):
    
    Vowels = ["a","e","i","o","u"]
    
    A = A.lower()
    
    for i in Vowels:         # if A in vowels
        if A == i:
            return True
    else:
        return False
        
    

def main():
    
    char = input("Enter a Character:")
    
    Result = ChkChar(char)
    
    if Result == True:
        print("Character is Vowel")
    else:
        print("Character is consonant")
    
if __name__ == "__main__":
    main()
