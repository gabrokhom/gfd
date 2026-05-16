#  Word Counter

# Ask the user to enter a sentence.

# Tasks:
# Count how many times each word appears
# Store the result in a dictionary

# Theword=input('enter a sentance: ')

# word=Theword.split()

# # print(word)

# word_count={}

# for eachword in word:
#     if eachword in word_count:
#         word_count[eachword]=word_count[eachword]+1
#     else:
#         word_count[eachword]=1

# print(word_count)




# Number Frequency Counter

# Ask the user to enter some numbers separated by spaces.

# Tasks:
# Count how many times each number appears
# Store the result in a dictionary


# numbers=input('enter some numbers separated by spaces: ')
# numbers_list=numbers.split()

# amount={}

# for number in numbers_list:
#     if number in amount:
#         amount[number]=amount[number]+1
#     else:
#         amount[number]=1

# print(amount)

# Inventory Manager

# Create a dictionary of products and stock quantity.

# Example:

# inventory = {
#     "pen": 20,
#     "notebook": 15,
#     "eraser": 10
# }
# Tasks:
# Reduce stock when an item is sold
# Add stock for new items
# Print items with stock less than 5


inventory = {
    "pen": 20,
    "notebook": 15,
    "eraser": 10
}

item=input('enter item sold ')
quantety=int(input('enter quantety sold '))

if item in inventory:
    inventory[item]=inventory[item]-quantety
else:
    print('invalid item ')

add=input('what do we need to add?: ')
much=int(input('how many do we need to add?: '))
inventory[add]=much
print('item added')

for item in inventory:
    if inventory[item]<=5:
        print(inventory[item])

print(inventory)
