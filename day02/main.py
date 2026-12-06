# built-in functions and variables
# built-in functions
print("hello world")
len('reservation') # prints the number of characters, len() doesn't work on integers
type({'color':'blue', 'team':'Golden State Warriors','has_steph_curry':True})
str(10) # converts 10 into '10'

x = 2500
print(str(x)) # converts 2500 into a string
int('10') # converts '10' into 10
print(float(300)) # converts 300 into 300.0
input('What is your name?:') # it takes user input

print(min(20,40,19,50)) # gives the minimum value
min([20,40,50,70]) # takes the list as an argument and returns the minimum value
max(90,1000, 400000) # gives the maximum value
print(max([500,501,499,6,200.9, 501.99])) # takes the list as an argument and returns max value

print('sincerely', ',', 'Ethan', 'Kim')

user_age = input('How old are you?')
# input always returns a STRING, make sure to convert to an integer
print(user_age)

num_user_age = int(user_age)
till_20 = 20 - num_user_age
print('You are', till_20, 'years til 20')

name = 'Ethan'
print(type(name))

num1 = 1+1j 
print(type(num1))

pi = 3.14159265
print(type(pi))

directory = {
    'mother':'Caroline',
    'High School':'Xavier',
    'College': 'University of Pennsylvania',
    'age':18
}
print(type(directory))

integer = 100
print(float(integer))

string = '200'
integer_to_string = int(200)
print(integer_to_string)

first_name = 'Zachary'
name_to_list = list(first_name)
print(name_to_list)

num2 = 30
num3 = 5
exp = num2 ** num3
print(exp)

num4, num5 = 5, 10
print(num4*num5)

name = input('what is your name?')
country = input('what country are you from?')

print('name:', name)
print('country of origin:', country)

nem = 'Ethan'
print(len(nem))
nem1 = len(nem)

nim = 'Kim'
nim1 = len(nim)
diff_tween_first_and_last_name_letters = nem1 - nim1

print(nem + ' ' + nim)

print('Your first name is', diff_tween_first_and_last_name_letters, 'letters longer than your last name')

# boolean type conversion
print(bool(0)) # false
print(bool(x)) # true
print(bool([])) # false
print(bool("the truth")) # true

# list, set, and tuple conversions
my_list = [1,2,3,4]
as_tuple = tuple(my_list)
print("List to Tuple:", as_tuple)

as_set = set(my_list)
print("List to Set", as_set)
back_to_list = list(as_set)
print("Set to List:", back_to_list)

# quick way to deduplicate a tuple
unique_tuple = tuple(set((10, 20, 20, 30))) # sets only hold unique values, which is why deduplication happens
print('Deduplicated tuple:', unique_tuple) # (10, 20, 30)

# converting to a dictionary
pairs = [('a', 1), ('b', 2), ('c', 3)]
from_pairs = dict(pairs) 
print(from_pairs)

# converting to dict from two separate lists, keys and values
keys = ['name', 'age', 'city']
values = ['Jordan', 21, 'Philadelphia']
from_zip = dict(zip(keys,values))
print(from_zip)

print('Hello', 'World', sep='-', end='!\n')

print(abs(-10)) # absolute value, prints 10
print(round(3.14, 2)) # 3.14, rounds to two decimal places
numbers = [2, 7, 86, 110, 32, 21, 66, 12]
print(max(numbers)) # 110
print(min(numbers)) # 2
print(sum(numbers)) # adds them all together
print(pow(2,3)) # 8 (2 to the power of 3)
print(divmod(17, 5)) #(3,2) -> quotient, remainder
print(divmod(12, 3)) #(4,0)
print(min(9, 8, 12)) 