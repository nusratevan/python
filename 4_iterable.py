
#! To use 'for' loop in python you need 'iterable object'.
    # An 'iterable object' is such object that can return an 'iterator'

    # By which 'for' loop access each pointer address one by one.

#? Iterable: (পুনরাবৃত্তিযোগ্য)
    #* An object that has an __iter__() method. Examples include lists, tuples, strings, dictionaries, sets, and more.

#? Iterator: (পুনরাবৃত্তিকারী)
    #* An object returned by the iterable’s __iter__() method. It has a __next__() method, which returns the next element in the sequence.

#? Iteration: (পুনরাবৃত্তি)
    #* The process of looping over the elements/items is called "iteration"

#? Iterate: (পুনরাবৃত্তি করা)


#! 'for' loop does the following steps internally:

    #? Calls the __iter__() method on the iterable to get an iterator.

    #? Calls the __next__() method on the iterator repeatedly to get each element.

    #? Stops the loop when 'StopIteration' exception is raised, indicating no more elements.

lst = [1,2,3,4,5] # This is an object . this object will be a iterable object if this object return an iterator

ob1 = lst.__iter__() # This iter method will return me iterator
# ob1 is 'list iterator'
print(ob1)

#! Manual iteration:
print(ob1.__next__()) # 1
print(next(ob1))      # 2
print(ob1.__next__()) # 3
print(ob1.__next__()) # 4
print(ob1.__next__()) # 5


print(end="\n\n")


iterator = lst.__iter__()
while True:
    try:
        i = iterator.__next__()
    except StopIteration:
        break
    print(i)


print(end="\n\n")

for i in list:
    print(i)
    
# iterable , iterator , iteration
# __iter__ == iter(),  __next__ == next()




#! The Simplest Rule:
    # If an object has an __iter__() method, it’s an iterable.

    # If it also has a __next__() method, it’s an iterator.


# Testing range
r = range(5)
print(hasattr(r, '__iter__'))  # True, so it's iterable
print(hasattr(r, '__next__'))  # False, not an iterator



#* Generator function
def gen():
    yield 1
    yield 2
    yield 3

g = gen  # This is a function
print(hasattr(g, '__iter__'))  # False, not iterable
print(hasattr(g, '__next__'))  # False, not an iterator


# Generator object
g_obj = gen()  # This creates a generator object
print(hasattr(g_obj, '__iter__'))  # True, iterable
print(hasattr(g_obj, '__next__'))  # True, iterator

