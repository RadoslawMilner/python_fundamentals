# Module 04.3 - Functions: Advanced Parameters

## EXERCISE 37 - Mutable Default Argument
def add_item(item, items=[]):
    items.append(item)
    return items

first = add_item("apple")
second = add_item("banana")

print(first) # Output: ['apple', 'banana']
print(second) # Output: ['apple', 'banana']

# First and second have same elements, because, when to first has been assigned add_item("apple") call function, then this first was ["apple"]
# With second call, the items has been mutated. it is still one object, which has been assigned to two variables. which are now share 1 object.
# it is incorrect to define function with mutable default param. This default param should be items=None. And should be added a condition at the start of the function, to check if items is None
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

# now we create a new list/object. with each call that function we just add item, to new list. ofcourse, due to fact, that this is still default param, we can pass some list also.
first = add_item("apple")
first
# ['apple']
second = add_item("banana")
first
# ['apple']
second
# ['banana']
add_item("mango", ["tree", "dog", "hill"])
# ['tree', 'dog', 'hill', 'mango']
