name = "Joey" # stores a single value in a variable
print(name[0:2])

age = 15
# a collection is going to allow us to store multiple values under one name

# a list  - use []
# lists can be changed, can have duplicates, have positions (ordered)
games = ["fortnite", "hollow knight", "hollow knight silksong", "megabonk", "vampire survivors", "american truck simulator", "euro truck simulator 2", "elden ring", "elden ring nightreign"]

print(games)
# accessing items in the list:
# single item: 
print(games[2]) # lists are zero indexed - the first element is index 0
#subset of the list:
print(games[1:3])
#you can also use the step function
print(games[0:4:2])
#this is the same as
print(games[::2])

#but you can crash!
#IndexError: list index out of range
#print(games[67])

#you can know how long a list is
print(len(games))
#get the last element
print(games[-1]) # the python way
print(games[len(games)-1]) #common in other languages

#looping through a list
for game in games:
    print(game)

#find available methods
print(dir(games))
#print help docs
#print(help(list))

games.reverse()
print(games)
games.sort(reverse=True)
print(games)

#see if an item is in the lsit
print(f"is elden ring in our list: {"elden ring" in games}")
print(f"is mario in our list: {"mario" in games}")

#change an element in the list
games[0] = "mario"
print(games[0])

elden_index = games.index("elden ring") 
games[elden_index] = "overflow the game"
print(games)

#empty a list
#games.clear()
#print(games)

#add element to the end of a list:
games.append("jojos all star battle r")
print(games)
#insert an element
games.insert(1, "donkey kong")
print(games)
#remove element from list
games.remove("fortnite")
print(games)