# sets - unordered and unindexed, used to store unique items
st = {'item1', 'item2', 'item3', 'item4'}

# set 
sports_brands = {'nike', 'adidas', 'puma', 'under armour'}
len(sports_brands)
print(sports_brands)
print(len(sports_brands))

# checking an item
streaming = {'Netflix', 'Prime Video', 'Hulu', 'AppleTV'}
print(streaming)
print('HBO' in streaming)
print('Netflix' in streaming)

# adding items to a set
family = {'Won', 'Caroline', 'Ethan', 'Jaden'}
family.add('member5')
print(family)

# update method to add multiple items
mlb_teams = {'angels', 'dodgers', 'padres', 'diamondbacks'}
mlb_teams_east = {'mets', 'yankees', 'red sox', 'marlins', 'phillies'}
mlb_teams.update(mlb_teams_east)
print(mlb_teams) # the order of the output varies every time

famous_people = {'timothee chalamet','brad pitt', 'tom cruise', 'michael b. jordan'}
more_celebrities = ['justin bieber', 'jeff bezos', 'johnny manziel']
famous_people.update(more_celebrities) # .update can take lists, sets, and other iterables
print(famous_people)

# removing items from a set 
mumford_songs = {'stay', 'i will wait', 'monster', 'delta', 'october skies', 'wilder mind'}
print(mumford_songs)
mumford_songs.remove('monster')
print(mumford_songs)

# .pop() method, removes a random item from the set
mumford_songs.pop()
print(mumford_songs)
removed_item = mumford_songs.pop()
print(removed_item)

# clearing items in a set
mumford_songs.clear()
print(mumford_songs)

# deleting a set
st = {'item1', 'item2'}
del st 

# convert list to a set, conversion removes duplicates and only unique items will be reserved
banks = ['Goldman', 'JPMorgan','Citi', 'Wells Fargo', 'Goldman', 'Morgan Stanley']
banks = set(banks)
print(banks)

# joining sets, .union() method
prem_teams1 = {'Man City', 'Chelsea', 'Liverpool', 'Man United'}
prem_teams2 = {'Tottenham', 'Brighton', 'Leeds', 'Sunderland'}
prem_teams = prem_teams1.union(prem_teams2)
print(prem_teams)

# finding intersection items
roster1 = {'Cooper Flagg', 'Trae Young', 'Anthony Davis', 'Lebron James', 'Bill Lambier'}
roster2 = {'Luca Doncic', 'Kevin Durant', 'Cooper Flagg', 'Lebron James', 'Kemba Walker'}
roster_overlap = roster1.intersection(roster2)
print(roster_overlap)

# checking subset and superset
# subset: .issubset(), true or false
# superset: .issuperset(), true or false
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
print(even_numbers.issubset(whole_numbers))
print(whole_numbers.issuperset(even_numbers))

# checking difference between two sets
odd_numbers = whole_numbers.difference(even_numbers)
print(odd_numbers)

# finding symmetric difference between two sets
# symmetric difference returns a new set containing all items that are in either of the two sets, but not in both
# drops everything they have in common and keeps only the unique items from each side 
players = {'marcus rashford', 'son heung-min', 'josko gvardiol', 'harry wilson', 'brian brobbey', 'pedro neto'}
favorite_players = {'son heung-min', 'harry kane', 'gareth bale', 'harry wilson', 'brain brobbey'}
players_list = players.symmetric_difference(favorite_players)
print(players_list)

# joining sets
# isdisjoint() method 
# if they don't have common items, they are disjoint sets
breakfast_foods = {'eggs', 'pancakes', 'bacon', 'sausage', 'hashbrowns'}
my_favorite_foods = {'eggs', 'beef', 'chicken', 'pasta'}
bad_foods = {'legumes', 'artichoke', 'rice pudding'}
print(breakfast_foods.isdisjoint(my_favorite_foods))
print(bad_foods.isdisjoint(my_favorite_foods))


