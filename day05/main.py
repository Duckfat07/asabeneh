# four collection data types in python
#list: ordered and mutable (able to be changed), allows duplicates. uses square brackets []
# tuple: ordered and immutable, allows duplicates. uses parentheses and commas
# set: unordered, unindexed, immutable, but can add new items to the set. duplicates not allowed. curly brackets and commas. 
# dictionary: unordered, mutable, and indexed. No duplicate members. curly brackets and colons

# lists
lst = list()

empty_list = list() # this list contains absolutely nothing
print(len(empty_list)) #0 

# two ways to create lists. 
# first one is by using the built-in list() constructor
# second one is by using square brackets []
lst = []

fruits = ['grapes', 'oranges', 'strawberries', 'mangoes']
print(len(fruits))
print(fruits)

countries = ['Finland', 'Sweden', 'United States']
print(len(countries))
print(countries)

lst = ['Ethan', 18, {'country': 'America', 'city':'New York'}] # lists can contain other data types. 
# lists are square brackets, dictionaries and sets utilize curly brackets

# access items using postive indexing
teams = ['Tottenham', 'Man City', 'Everton', 'Liverpool']
print(teams[0])
print(teams[1] + ' ' + 'and' + ' ' + teams[2])

last_index = len(teams) - 1
last_team = teams[last_index] 

# accessing list items using negative indexing 
players = ['Jasper', 'Mario', 'Ethan', 'Ian']
first_player = players[-4]
last_player = players[-1]
second_last = players[-2]
print(last_player, second_last, first_player)

# unpacking list items
lst = ['one', 'two', 'three', 'four', 'five', 'six']
a, b, c, *rest = lst # order matters, lst should be on the right
print(a)
print(b)
print(c)
print(rest)

first, second, third, *rest, tenth = [1, 2, 4, 5, 6, 7, 8, 9, 10]
print(first)
print(second)
print(third)
print(rest)
print(tenth)

countries = ['Korea', 'USA', 'Japan', 'Germany', 'France', 'Canada', 'Albania', 'Bosnia', 'Bulgaria', 'Croatia']
kor, usa, jpn, ger, fr, can, *balkans = countries 
print(kor)
print("the balkans:", balkans)
print(usa)
print(fr)
print(ger)

# slicing items from a list 
# positive indexing: we can specify a range of positive indexes by specifying the start, end, and step. the return value will be a new list. 
cities = ['New York', 'Toronto', 'Philadelphia', 'Boston']
print(cities)
all_cities = cities[0:4]
print(all_cities)
all_cities = cities[0:]
print(all_cities)
first_three = cities[0:3] # this should print the first three
print(first_three)
# negative indexing 
all_cities = cities[-4:]
print(all_cities)
middle_two = cities[-3:-1] 
print(middle_two)
reverse_cities = cities[::-1]
print(reverse_cities)
last_three = cities[-3:] # this should print Toronto, Philadelphia, and Boston
print(last_three)

# modifying lists, lists are mutable
teams = ['Chelsea', 'Tottenham', 'Wolves','Liverpool']
teams[0] = 'Manchester United'
print(teams) # ManU should replace Chelsea

teams[1] = 'Hull City'
print(teams)
last_index = len(teams) - 1
teams[last_index] = 'Barcelona'

# checking items in a list, check if it is a member of a list using in operator
carbs = ['bread', 'oatmeal', 'pasta', 'potatoes']
does_exist = 'bread' in carbs
print(does_exist)
does_exist = 'grits' in carbs
print(does_exist)

# adding items to a list
# lst = list()
# lst.append(item)
sweets = ['brownies', 'chocolate', 'ice cream', 'sundae']
sweets.append('cake')
print(sweets)
sweets.append('candy')
print(sweets)

# inserting items into a list
flavors = ['vanilla', 'chocolate', 'strawberry']
flavors.insert(2, 'cookie') # places cookie between chocolate and strawberry
print(flavors)
flavors.insert(1, 'mango') # number indicates placement
print(flavors)

# removing items from a list 
classes = ['writing', 'math', 'BEPP', 'French', 'WH1010']
classes.remove('writing')
print(classes) 

# removing items using pop() method
appliances = ['oven', 'microwave', 'fridge']
appliances.pop() # when no index is specified, pop removes the last item
print(appliances)

ice_cream = ['vanilla', 'chocolate' , 'cookies and cream']
ice_cream.pop(1) 
print(ice_cream)

# removing items using del
cheese = ['swiss', 'brie', 'cheddar', 'camembert']
del cheese[0]
print(cheese)

# clear method, empties the list
drinks = ['tea', 'coffee', 'matcha', 'latte']
drinks.clear()
print(drinks)

# copying a list
schools = ['Penn', 'Princeton', 'Harvard', 'Yale']
schools_copy = schools.copy()
print(schools_copy)

# Joining lists, the + operator is one way to do this
other_schools = ["Columbia","Brown","Dartmouth","Cornell"] 
ivy_league = schools + other_schools # using plus operator
print(ivy_league)

# the extend method is another way to do this
supermarkets = ['Wegmans', 'Whole Foods', 'Kroegers']
more_grocers = ['Erewhon', 'shoprite']
supermarkets.extend(more_grocers) # no need to create another variable here, supermarkets is the extended list
print(supermarkets)

McClelland = ['sushi','chicken bowl','udon']
Houston = ['taverna','bento','34th']
McClelland.extend(Houston)
print('Foods at McClelland and Houston:', McClelland)

# count method, returns number of times an item appears in a list
fruits = ['banana', 'banana', 'banana', 'orange', 'mango']
num_banana = fruits.count('banana')
num_orange = fruits.count('orange')
print(num_banana + num_orange)

# index method
ages = [22, 23, 67, 85, 88, 96, 23, 21, 17, 23]
print(ages.index(23))
num_age = ages.count(23)
print(num_age + ages.index(23))

# reversing a list
list = ['wow', 'stupid', 'are', 'you']
list.reverse()
print(list)

# sorting list items
nba_teams = ['Knicks', 'Clippers', 'Celtics', 'Lakers']
nba_teams.sort() # ascending alphabetical order
print(nba_teams)
nba_teams.sort(reverse=True) # descending alphabetical order
print(nba_teams)

# sorted() returns the ordered list without modifying the original list example
print(sorted(nba_teams))
# reverse order
nba_teams = sorted(nba_teams,reverse=True)
print(nba_teams)

# exercises of day05
companies = ['apple', 'microsoft','nvidia', 'tesla','IBM']
print(len(companies))
print(companies[0])
print(companies[2])
print(companies[4])

# adding items to a list
companies.append('google')
print(companies)
print(companies[-1])

# list review
# making a list
dwelling_places = ['house', 'mansion', 'apartment','studio']
print(dwelling_places)
print(len(dwelling_places))
# positive indexing, first term is index 0
print(dwelling_places[0])
second_dwelling = dwelling_places[1]
print(second_dwelling)
# negative indexing, -1 refers to the last item, -2 refers to the second last item
awesome_men = ['Jesus','Abraham Lincoln','Alexander the Great']
print(awesome_men[-1]) # should print Alexander the Great
the_GOAT = awesome_men[-3]
print(the_GOAT) 
# unpacking list items
# method 1
ice_creams = ['vanilla', 'chocolate', 'mint chip', 'cookies and cream']
one, two, *rest = ice_creams
print(one)
print(two)
print(rest)
# method 2
first, second, third, *rest, tenth = [1,2,3,4,5,6,7,8,9,10]
print(first)
print(rest)
print(tenth)

# method 3
smash_bro_characters = ['mega man', 'ganondorf','mario', 'luigi','peach','bowser','ike','little mac','sonic']
mm, gando, *nintendo, ikey, boxer, hedgehog = smash_bro_characters
print(nintendo)
print(ikey)

# slicing items from a list 
# using a range of positive indexing 
grocery_list = ['eggs','bread','yogurt','milk','beef','chicken']
dairy = grocery_list[2:3] # does not include the first index
every_second_item = grocery_list[::2] # step size of 2 
# using negative indexing
food_taste = ['salty', 'sweet', 'spicy', 'umami']
all_tastes = food_taste[-4:] # returns all fruits
first_three = food_taste[-3:-1] # it does not include the last index
reverse_food_tastes = food_taste[::-1] # egative step will take the list in reverse order

# modifying lists, lists are mutable
food = ['ham','chicken wings','quail eggs','noodles']
food[0] = 'roast beef' # this should replace the first term
food[2] = 'cottage cheese' # this should replace the third term
food[-1] = 'rice'
print(food)
last_index = len(food) - 1
food[last_index] = 'dumplings'
print(food)

# checking items in a list, use the in operator
best_of_tv = ['The Wire', 'Breaking Bad','Seinfeld', 'Curb Your Enthusiasm']
does_exist = 'The Wire' in best_of_tv
print(does_exist)

# adding items to a list, use .append()
water = ['tap', 'still', 'sparkling']
water.append('seltzer')
print(water)

# inserting items in a list, use .inset() method
shoes = ['sneakers','loafers', 'sandals']
shoes.insert(2, 'low-tops')
print(shoes)

# removing items in a list
NJ_cities = ['Ramsey','Morristown','Palisades Park','Trenton', 'Newark', 'Camden', 'Princeton']
print(NJ_cities)
NJ_cities.remove('Princeton')
print(NJ_cities)
NJ_cities.pop(0)
print(NJ_cities)
del NJ_cities[0:2]
print(NJ_cities)

# clearing list items
presidents = ['Andrew Johnson', 'Donald Trump','Joe Biden']
print(presidents)
presidents.clear()
print(presidents)

# copying lists
athletes = ['jordan', 'lebron', 'woods', 'williams', 'dempsey', 'donovan']
team_usa = athletes.copy()
print(athletes.copy())
print(team_usa)

# joining lists
# + plus operator
retailers = ['Costco', 'BJ\'s','Sam\'s Club']
print(retailers)
mall_shops = ['Nike','Adidas','HomeGoods','J.Crew']
print(mall_shops)
*rest, three, four = mall_shops
print('The sports stores at the mall are:', rest)
stores = retailers + mall_shops
print(stores)

# .extend() method
fast_food = ['McDonald\'s', 'Burger King','Popeyes','KFC']
more_chains = ['Chipotle', 'Panera', 'Cava']
fast_food.extend(more_chains)
print('food chains:', fast_food)

# counting items in a list
item1 = 'driver'
golf_clubs = ['driver', 'hybrid', '8 iron', 'putter']
print(golf_clubs.count(item1))
ages = [18, 17, 25, 30, 29, 24, 18, 24, 24, 25, 24, 36, 24]
print(ages.count(24))

# finding the index of an item within a list
fruits = ['kiwi', 'grapes', 'orange', 'strawberry']
num1 = fruits.index('grapes')
print(num1)

# reverse method - reverses the order of the list
fruits.reverse()
print(fruits)

# sorting
numbers = [1, 10, 23, 42, 11, 4, 84, 54, 39]
letters = ['a', 'v', 'm', 'e', 'r', 'g','z','e','g','p','l' ]
numbers.sort()
letters.sort()
print(numbers)
print(letters)
numbers.sort(reverse=True)
print(numbers)
letters.sort(reverse=True)
print(letters)
# python automatically puts capital words before lowercase words like "Zebra" will be placed before "apple" so it becomes necessary to a key in the sort method paranthesis
words = ['Zebra', 'apple', 'cart', 'Tea', 'boxer','Yoga']
words.sort()
print(words)
words.sort(key=str.lower)
print(words)

# sorted() method returns the ordered list without modifying the original list example, which means that in the print statement you can use the sorted() method
candy = ['twix', 'kitkat', 'warheads','startbursts','bueno','cadbury']
print(sorted(candy))

