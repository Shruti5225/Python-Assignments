# Problem Statement: Write a program which displays 10 to 1 on screen
#Output: 10  10 9 8 7 6 5 4 3 2 1

def Display():
    for i in range(10,0,-1):
        print(i,end=" ")     # can also use sep=" "
        

def main():
    Display()
        
if __name__ == "__main__":
    main()





# learn print() built in parameters
#Feature	       sep	                                   end
#Full form	   Separator	                          Ending
#Purpose	   Separates multiple values	          Controls what comes after a print statement
#Default	   " "                                    "\n"
#Used between  Values in one print statement	      Consecutive print statements
#Example	   sep=""-""                              end="" ""

#- sep → What goes between values?
#- end → What goes after the print statement?
#- "\n" → New line.
#- "\t" → Tab space.
#- "" → Nothing.
