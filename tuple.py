"""
a tuple is:
Ordered (we access elements by index)
unchangable (immutable) - we can not add/remove or change values
Allows duplicates
Faster than a list
"""

#tuples use ()
fruits = ('fruit', 'more fruit', 'even more fruit','extra fruit', 'fruit')
print(len(fruits))
print(fruits[1])

#see if value in tuple
print('fruit' in fruits) # True
print('super fruit' in fruits) #False

print(fruits.count('fruit'))

#print(fruits.index('more fruit'))
#print(fruits.index('car'))

index = 0
while index < len(fruits):
    print(fruits[index])
    index += 1

for fruit in fruits: 
    print(fruit)