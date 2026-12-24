# tuples - collection of different data types which is ordered and immutable, written using parantheses
# to get length of a tuple 
tpl = ('cool','awesome','great','splendid')
print('Synonyms of rad:', tpl)
length_of_tuple = len(tpl)
print(length_of_tuple)

# positive and negative indexing
cars = ('Lexus', 'Volvo', 'Mercedes', 'BMW')
print(cars[0])
print(cars[3])
print(cars[-1])
print(cars[:-1]) # prints a new list containing every item in cars except the last one, leaving the start blank tells python to begin at the very first item(index 0), after the colon, the -1 sets the stopping point at the last item because ppython slices stop right before the ending index, the last element is left out
last_index = len(cars) - 1
last_car = cars[last_index]
print(last_car)

# slicing tuples 
ai_models = ('Claude', 'ChatGPT', 'Gemini', 'Muse', 'Copilot', 'DeepSeek', 'Grok')
best_two = ai_models[0:2] # python stops right before ending index, so to include index [1], make sure you put index[2] as ending index
print(best_two)
all_models = ai_models[-4:]
print(all_models)

# tuples to lists, tuple is immutable if we want to modify a tuple change to a list
fruits = ('kiwi', 'watermelon', 'kumquat', 'mango')
fruits = list(fruits)
print(fruits)
fruits = tuple(fruits)
print(fruits)

#checking item in tuple
print('kiwi' in fruits)
print('apple' in fruits)

# joining tuples
tropical_fruits = ('mango', 'pineapple','banana', 'dragonfruit')
stone_fruits = ('cherries', 'peaches', 'plums', 'dates')
fruits = tropical_fruits + stone_fruits
print(fruits)

# deleting tuples
flowers = ('rose','hydrangea','orchid','sunflower')
del flowers
print(flowers) 

