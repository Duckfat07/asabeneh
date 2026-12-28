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



