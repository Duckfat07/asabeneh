import mymodule 
print(mymodule.generate_full_name('Ethan', 'Kim')) 

from mymodule import generate_full_name, sum_two_nums, person, person1, gravity
print(generate_full_name('Won', 'Kim'))
print(sum_two_nums(23, 46))

mymodule.person(firstname='Ethan',lastname='Kim',age=18)
# python will automatically convert this into a dictionary because of the two asterisks in the function parameter
# effectively creates:
# kwargs {
#   'firstname':'Ethan',
#   'lastname':'Kim',
#   'age':18 
# }

# *args = positional arguments
# stores values in a tuple, access by indexing
# **kwargs = keyword arguments
# stores values in a dictionary, access by keys

print(gravity(100))
person_info = {
    'firstname':'Ethan',
    'lastname':'Kim',
    'age':18
}
print(person_info['firstname'])

# another way to do it
person_info = person1(firstname='andrew',lastname='jackson',age=18)
print(person_info['lastname'])

person(name='Alex',age=20,major='Computer Science')

# importing functions from a module and renaming
from mymodule import generate_full_name as fullname, sum_two_nums as total, person as p, person1 as p1, gravity as g
print(fullname('bob', 'stevens'))
print(total(80, 175))
print(g(50))
print(p(name='Alex',age=20,major='History'))
person_info = p1(name='Gandalf',age=1000,tool='staff')
print(person_info['tool'])

# I used terminal commands to create directories. python's os module lets you perform similara operations programatically
# os module provides functions for creating, changing current working directory, and removing a directory(folder), fetching its contents, changing and identifying the current directory
import os
# creating a directory, will return error if directory already exists
os.mkdir('directory_name')
print(os.getcwd())
# changing the current directory
os.chdir('directory_name')
# getting current working directory
print(os.getcwd())
# move back to parent directory
os.chdir('..')
# removing directory
os.rmdir('directory_name')

# sys module is a built-in pytho module that gives you access to information
# sys module provides functions and variables used to manipulate
# fuction sys.argv returns a list of command line arguments passed to a python script
# the item at index 0 in this list is always the name of the script, at index 1 is the argument passed from the command line
import sys
# print(sys.argv[0], argv[1], sys.argv[2])
if len(sys.argv) >= 3:
    print('Welcome {}. Enjoy {} challenge!'.format(sys.argv[1], sys.argv[2]))
else:
    print('Please provide your name and challenge.')
# other useful sys commands
sys.exit()
# to know the largest integer variable it takes
sys.maxsize
# to know the environment path
sys.path
# to know the version of python you are using 
# sys module 

# statistics module - provies functions for mathematical statistics of numeric data
from statistics import * # importing all the statistics modules
ages = [20, 20, 4, 24, 25, 22, 26, 20, 23, 22, 26]
print(mean(ages))
print(median(ages))
print(mode(ages))
print(stdev(ages))

# math module - contains many mathematical operations and constants
import math
print(math.pi)
print(math.sqrt(2))
print(math.pow(2, 3))
print(math.floor(9.81)) # rounds down to 9, lowest whole number
print(math.ceil(9.81)) # rounds to 10, highest 
print(math.log10(100))

from math import pi
print(pi)

from math import pi, sqrt, pow, floor, ceil, log10
# could also replace this line with 
# from math import *
print(pi)
print(sqrt(2))
print(pow(2,3))
print(floor(6.7))
print(ceil(6.7))
print(log10(100))

# when we import we can also rename the function
from math import pi as PI
print(PI)

# string module
from string import ascii_letters, digits, punctuation
print(ascii_letters)
print(digits)
print(punctuation)

from random import random, randint
print(random()) # it doesn't take any arguments; it returns a value between 0 and 0.999
print(randint(5, 20))
print(randint(0,100))
print(randint(0, 1000))
print(randint((10, 30)))
