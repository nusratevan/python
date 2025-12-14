
#* while (condition): (This part is head)
    #* body of while loop
#* else:
    #* tail of the while loop
#TODO: Remember that tail is not mandatory for while loop.

#? We use 'boolean expression' or 'boolean data' as condition of the while loop
#? In while loop python keep executing the body as long as the condition is true


#! Key difference between 'if clause' and 'while loop' :-----
    #? if clause:
        # When the condition of the 'if clause' is True then the body of the if clause will be executed only once.

    #? while loop:
        # When the condition of the while loop is True then the body of the while loop will keep executing until the condition of the while loop become False.



#TODO: This is the structure of a while loop when using 'open boolean expression' as 'condition' 
    #* That means 'condition' must contain variable and that variable will be called 'loop variable'

    #! Initialization:
        #? 'Initialize' any variables used in the 'boolean expression' before the while loop starts.

    #! Updating:
        #? Ensure the 'boolean expression' can eventually become False, usually by updating variables inside the loop 




#! Count-up loop / incrementing loop:

count = 0 #? 'count' is 'loop variable' 
while (count < 3): #? 3 is upper bound
    print("Meow")
    count = count + 1


#! Counts-down loop / decrementing loop:

left = 3  #?  'left' is 'loop variable' 
while (0 < left): #? 0 is lower bound
    print("Meow")
    
    left = left - 1

#! These two are regular counter-controlled loop


#! Loop variable:
    # A variable whose value determines whether the loop continues or terminates / 'variable' of a loop's condition is called 'loop variable' of that loop.
    #* There are three types of loop variable:
        #? 1. Counter variable:
            # A counter variable is any variable that controls the loop and is systematically updated toward the termination condition.
            #! 👉 A counter variable is used to count iterations.
        #? 2. flag / boolean variable:
            # A boolean variable (or flag variable) is a variable that can take only two values: True or False and is used to control the flow of a program or loop.
        #? 3. State variable:
            # A variable whose value represents the 'current state' of the 'computation', and which is updated every iteration according to the algorithm — regardless of whether it grows, shrinks, or changes irregularly.
            #! 👉 A state variable is used to represent the progress of the algorithm itself.
        #? 4. n:
            # A sentinel variable is a variable whose value is compared to a special marker (called the sentinel) to decide when to stop the loop.

#TODO: Depending on the 'condition type' of a loop, there are two type of while loop:

#* 1. Open while loop:
    # A loop is an 'open while loop' if its condition is an 'open boolean expression' or if a loop has 'loop variable' it will be called an 'open while loop'
    #TODO: Depending on the 'loop variable type' there are 4 types of open while loop:
        #? 1. Counter-controlled loop (use counter variable)
        #? 2. state-controlled loop (Use state variable)
        #? 3. Sentinel-controlled loop (Use sentinel variable)
        #? 4. flag-controlled loop (use flag variable)

#    * Counter-controlled loop:
    # If the loop variable functions as a counter (i.e., it progresses through
    # numeric steps to control how many iterations occur), the loop is a counter-controlled loop.

    #TODO: Types of counter-controlled loops (based on step behavior):

        #? 1. Regular Counter-controlled Loop  (fixed step)
            #The counter updates by a constant, predictable step (e.g., +1, –1, +0.5, etc.)
            # The number of iterations is known or predictable.

        #? 2. Irregular Counter-controlled Loop  (variable step)
            # The counter updates by different amounts depending on conditions.
            # Iterations cannot be predicted in advance.

        #! Direction:
        # Count-up loop  (counter increases)
        # Count-down loop  (counter decreases)


#       * State-controlled loop:
        # If the loop variable represents a *changing state* of the problem rather than a numeric counter, the loop is a state-controlled loop.
        # The loop continues while the state satisfies some condition.

        #TODO: Types of state-controlled loops (based on state behavior):

            #? 1. Regular State-controlled Loop  (predictable evolution)
            # The state changes in a consistent, predictable way (e.g., repeatedly dividing by 10, halving, doubling, etc.)

            #? 2. Irregular State-controlled Loop  (algorithmic/conditional evolution)
            # The state changes unpredictably due to complex logic (e.g., while simulating physics, searching a tree, parsing input)

            #! Direction:
            # State grows
            # State shrinks


#* 2. Closed while loop:
    # A loop is a 'closed while loop' if its condition is a 'close sentence' or if a loop does not have 'loop variable' it will be called a 'closed while loop'


#TODO: Depending on iteration count predictability there are two types of loop:

#* definite loop (Determinate loop):
    # A loop whose number of iterations is known before it starts.
    #? Out of all 'open while loops' regular counter-controlled loops and regular state-controlled loops are definite loop'
 #* indefinite loop (Indeterminate loop):
    # A loop whose number of iterations is not known before it starts.
    #? All closed loops are indefinite loop



# Open vs Closed (condition type)
# Counter vs flag (loop variable type)
# Definite vs Indefinite (iteration count predictability)
# Regular vs Irregular (counter or state variable updating predictability)




#! A sentinel-controlled loop
x = input("Enter a number (or 'END' to stop): ") 

while (x != "END"): # x is sentinel variable, here "END" is called sentinel value
    print("You entered:", x)
    x = input("Enter a number (or 'END' to stop): ")




