# Module 07.1 — Iterators

## EXERCISE 86
numbers = [10, 20, 30]
iter(numbers) is numbers
# False
# because iterator != iterable. because their protocols differs.
iterator1 = iter(numbers)
iterator2 = iter(numbers)
# the states should be independent
next(iterator1)
# 10
next(iterator2)
# 10
next(iterator2)
# 20
# they are independent:
next(iterator1)
# 20
iter(iterator1) is iterator1
# True
# because iterator is also iterable.
iter(iterator1) is iterator2
# False
# their states are different/independent. both these 2 iterators are two objects. each object should have its own state.
# just as it is wrote in docs and i cant put it in a better way:
# 'A container object (such as a list) produces a fresh new iterator each time you pass it to the iter() function or use it in a for loop'
