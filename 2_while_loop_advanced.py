 #TODO: This is the structure of a while loop when using 'closed sentence' as condition(boolean expression)
    #* That means the condition(boolean expression) will not contain any 'variable'.
    #? No variable initialization
    #? No variable updating.
    #? 'boolean expression' must be true
    #? Must use 'break' keyword to break out of loop


while True: #? This loop does not have any variable.
    x = input("guess a number: ")
    print(x)

    if (x == "42"): #? Do not forget to break the indefinite loop
        break

#TODO: This is a 'closed while loop'. 
#! Closed while loop does not have 'loop variable'
#! In a closed while loop, we do not know how many times the loop will iterate.

#! break:
    #* The 'break' statement in programming is used to exit a loop prematurely. When a break statement is encountered inside a loop, the loop terminates immediately, and the program continues with the next statement following the loop.
    #TODO: In a 'closed while loop' its mandatory to use 'break' keyword

# 2 + 4 + ... + 100
# In this series skip all the 10s

#* With using 'continue' keyword
sum = 0
k = 2 
while (k < 100):
    if (k % 10 != 0):
        sum = sum + k
    k = k + 2


#* Without using 'continue' keyword
sum = 0
k = 2 
while (k < 100):
    if (k % 10 == 0): #? its working like a guard clause for loop
        k = k + 2
        continue
    sum = sum + k
    k = k + 2
    continue #? Useless

#TODO: Most of the time using continue keyword is not mandatory.
#TODO: Using continue at the end of loop is useless.
#! continue
#* The 'continue' statement is used explicitly to skip the rest of the current 'iteration' and proceed to the next iteration of the loop. Without it, the loop will simply execute all the code in its block sequentially for each iteration.

#! 'continue' keyword will help you write guard clauses for 'loops'

#? While loops: Can be finite or infinite, depending on the condition provided and the logic within the loop.



#TODO: Here 'else clause' is part of the while loop. Else block will be executed if the condition of the while loop become False.

flag = True 
while flag: #? flag is 'loop variable'
    x = input("write:")
    if (x == "run else block"):
        flag = False
else: # not flag
    print("else block is running")

#TODO: 



#* In an open while loop, we sometimes know how many times the loop will iterate (counter loop) and sometimes we don't (boolean loop)

#* So, if you do not know how many time you want to iterate then you have to use while loop, there is no other option.

#* And if you do know how many times you want to iterate, you can use either a while loop or a for loop.

#! Remember while loop is more flexible than for loop.