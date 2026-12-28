# Module 04.2 - Functions — Parameters, Arguments & Scope

## EXERCISE 31 - Mutation
numbers = [1, 2, 3]
def modify(collection):
    collection.append(4)
    collection.append(5)

modify(numbers)
print(numbers) # Output: [1, 2, 3, 4, 5]
# mutation is in place change. it modifies shared object. both the caller: modify(numbers) and the function itself point to the same identity. then, these changes persists outside function.
# reassignment is a local binding. for example: collection = [ detach the local param from the original object. the callers variable remains without any change. because this rebinding is local to the function's space.
