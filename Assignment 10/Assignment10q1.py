#################################################################################################################
#Problem Statement: Write a program which accepts one number and print multiplication table of that number
#Input: 4
#Output: 4 8 12 16 20 24 28 32 36 40
##############################################################################################################

############################################################################################
# Function : TableOf()
#Description: Creates a table for parameter and appends to a list and return list
############################################################################################
def TableOf(Val):
    
    Mul = list()
    Res = 0
    
    for i in range(1,11):
        Res = Val * i
        Mul.append(Res)
    
    return Mul
        
#################################################################################################################################################
# Function name: main()
# Description: Main function. Takes one number as input and makes call for TableOf() function and displays the table of that number
################################################################################################################################################
def main():
    
    A = int(input("Enter number: "))
    
    Ans = TableOf(A)
    
# The * unpacks the list elements and passes them individually as arguments to the print() function.   [New Learning]
    print(* Ans)  
    

if __name__ == "__main__":
    main()
    
    
    




##############################################################################################
#Quick revision table for * 
#Use	                       Example	                 Purpose
#Multiplication	             5 * 2	            Multiply numbers
#Repetition	             """Hi"" * 3"	        Repeat sequences
#Unpacking	               print(*A)	        Unpack elements
#Variable arguments	     def Test(*args)	    Accept multiple positional arguments
#Extended unpacking	     A, *B = [1,2,3]	    Collect remaining elements
#Keyword-only separator	 def Test(A, *, B)	    Force keyword arguments
#Argument unpacking	     Test(*Numbers)        	Pass iterable elements separately
################################################################################################
