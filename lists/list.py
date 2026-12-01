fruits=["apple","banana","orange"]
print(fruits[0])
print(fruits[1])
#  change item
fruits[2]="pineappple"
print(fruits[2])

# add elemet in the last
fruits.append("Alice")
print(fruits)
# add item in the list anywhere
fruits.insert(1,"kiwi")
print(fruits)
print(fruits[1])

# remove by value
fruits.remove("kiwi")

# pop
fruits.pop()
del fruits[1]
print(fruits)