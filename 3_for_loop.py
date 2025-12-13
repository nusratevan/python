# Iterable objects:--(countable)
    # 1) string 
    # 2) set
    # 3) tuple
    # 4) list
    # 5) dict
    # 6) frozenset
    # 7) range() ....and so on   


#* for 'var' in iterable:
     #* body of for loop
#*else
    #* tail of for loop

# For loops: Generally definite, iterating over iterables.

y = 1

print( y in range(0, 10) ) # inside print that is a 'boolean expression' 
print("y =", y)
# structure of 'for' loop >>>>>>>>>>>>>>>>>>>>>>

for y in range(0, 10, 1): # here 'for' keyword assigning value from the range(0,10) to variable y one by one .
    print(y, "Meow")

print("y =", y)



print("length", len(range(0,10)))    
#! How many time 'for' loop will 'iterate' depend generally on the length of the 'iterable object' 



A = [10, 11, 12, 13, 14]
for i in A:  # 'i' is variable of the loop (traversal variable)
    print(i)
    A.remove(i)
print(A)
#? forward traversal-controlled loop


A = [10, 11, 12, 13, 14]
for i in reversed(A):  # 'i' is variable of the loop (traversal)
    print(i)
    A.remove(i)
print(A)
#? backward traversal-controlled loop


#! Positive indexing:
A = [10, 11, 12, 13, 14]
for i in range(0, len(A), 1):  # 'i' is variable of the loop (positive index)
    print(A[i])
    A.remove(A[i])
print(A)
#? forward index-controlled loop



A = [10, 11, 12, 13, 14]
for i in range(len(A)-1, -1, -1):  # 'i' is variable of the loop (positive index)
    print(A[i])
    A.remove(A[i])
print("backward index-controlled loop: ",A)
#? backward index-controlled loop


#! Negative indexing:
A = [10, 11, 12, 13, 14]
for i in range(-len(A), 0, 1):  # 'i' is variable of the loop (negative index)
    print(A[i])
    A.remove(A[i])
print(A)
#? forward index-controlled loop


A = [10, 11, 12, 13, 14]
for i in range(-1, -len(A)-1, -1):  # 'i' is variable of the loop (negative index)
    print(A[i])
    A.remove(A[i])
print(A)
#? backward index-controlled loop




#? count-up 
for i in range(0, 11, 1):  # 'i' is variable of the loop (counter)
    print(i)

i = 0 #? while version of that 'for loop'
while (i < 11):
    print(i)
    i += 1


#? count-down
for i in range(10, 0, -1):
    print(i)

i = 10 #? while version of that 'for loop'
while (0 < i):
    print(i)
    i -= 1




#* Using break
for i in range(10):
    if i == 5:
        break
    print(i)

#* Using continue
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

#* Using else
for i in range(10):
    if i == 11:  # Won't happen
        break
else:
    print("Loop completed without break")




#  recursion typically uses more memory and can be slower due to function call overhead, whereas iteration is generally faster and more memory-efficient. Recursion is often used for problems that can be broken into smaller, self-similar sub-problems, while iteration is preferred for repetitive tasks where efficiency is a priority.


#? traverse means to visit every element of a data structure, such as an array, linked list, or tree, at least once to perform a specific operation

#! We dont iterate through a list. We traverse a list using iteration.
#! “Traversal” just means walking through (all or some) elements of a data structure.

#! Generally 'for loops' are open loops.
#! Regular
#! Definite

#? There are 3 types of 'for loop' variable:
    #? traversal variable 
    #? counter variable
    #? index variable

# There are 3 types of 'for loop':
    # traversal-controlled ---- 1. forward 2. backward
    # counter-controlled  ----- 1. count-up 2. count-down
    # index-controlled ---------1. forward 2. backward