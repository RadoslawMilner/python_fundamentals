# Module 04.2 - Functions — Parameters, Arguments & Scope

## EXERCISE 30 - Reassignment
numbers = [1, 2, 3]
def modify(collection):
    collection = [10, 20, 30]

modify(numbers)
print(numbers) # Output: [1, 2, 3]
# Because numbers is the global scope variable. The collection is the local scope in the function. It does not change the numbers object.
