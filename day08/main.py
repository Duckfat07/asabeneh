# dictionaries: unordered, mutable, paired(key:value) data type
person = {
    'first_name':'Cooper',
    'last_name':'Flagg',
    'age': 19,
    'country':'United States of America',
    'is_married':False,
    'occupation':'basketball',
    'skills':['dunking', 'shooting', 'passing', 'defending'], 
    'place':'Dallas, TX'
}
print(person)
# dictionary length checks the number of 'key:value' pairs in the dictionary
print(len(person))

# accessing dictionary items by referring to its key name
print(person['first_name'])
# .get method, returns None is the key doesn't exist
print(person.get('address'))
print(person.get('country'))


# add items to a dictionary
person['college'] = 'Duke University'
person['skills'].append('driving to the rim')
print(person)

# modify items in a dictionary
person['is_married'] = True
print(person)

# checking keys in a dictionary
print('age' in person)
print('is_divorced' in person)

# removing key and value pairs from a dictionary
# pop(key) removes the item with the specified key name
person.pop('last_name')
# popitem() removes the last item
person.popitem() 
# del removes an item with specified key name
del person['occupation']
print(person)

# changing dictionary to a list of items
# items() method changes dictionary to a list of tuples
print(person.items())

person2 = {
    'first_name':'Jalen',
    'last_name':'Brunson',
    'age': 30,
    'country':'United States of America',
    'is_married':True,
    'occupation':'basketball',
    'skills':['scoring', 'shooting', 'passing', 'playmaking'], 
    'place':'New York, NY',
    'title':'King of New Yok'
}
# print(person2.clear()) # clearing a dictionary

# deleting a dictionary
# del person2 

# copying a dictionary
person2_copy = person2.copy()
print(person2_copy)

# keys method gives us all the keys of a dictionary as a list
keys = person2.keys()
print(keys)

# getting dictionary values 
values = person2.values()
print(values)

