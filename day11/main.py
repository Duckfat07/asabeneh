# functions in python
def generate_full_name():
    first_name = 'Ethan'
    last_name = 'Kim'
    space = ' '
    full_name = first_name + space + last_name
    print(full_name)
generate_full_name () # calling a function

def add_two_numbers ():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    print(total)
add_two_numbers() # calling the function

# function returning a value
def generate_full_name():
    first_name = 'Ethan'
    last_name = 'Kim'
    space = ' '
    full_name = first_name + space + last_name
    return full_name
print(generate_full_name())

# function with parameters
# you can set different data types as parameters (number, string, boolean,list, tuple, dictionary, or set as parameters)
def greetings(name):
    message = name + ', welcome to Python for Everyone!'
    return message
print(greetings('Asabeneh')) # calling the function, with 'Asabeneh' = name

# function examples
def add_ten(num):
    ten = 10
    return num + ten
print(add_ten(90))

def square_number(x):
    return x * x
print(square_number(2))

def area_of_circle(r):
    PI = 3.14
    area = PI * r ** 2
    return area
print(area_of_circle)

def sum_of_numbers(n):
    total = 0
    for i in range(n+1):
        total+=i
    return total
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050

def generate_full_name (first_name, last_name):
    space = ' '
    full_name = first_name + space + last_name
    return full_name
print('Full Name: ', generate_full_name('Asabeneh', 'Yetayeh'))

def sum_two_numbers(num_one, num_two):
    sum = num_one + num_two
    return sum
print('Sum of two numbers: ', sum_two_numbers(1, 9))
print(sum_two_numbers(2,3))

def calculate_age(current_year, birth_year): 
    age = current_year - birth_year
    return age
print('Age: ', calculate_age(2021, 1819))

def weight_of_object(mass, gravity):
    weight = str(mass * gravity)+ 'N'
    return weight
print('Weight of an object in Newtons: ', weight_of_object(100, 9.81)) 

def print_fullname(firstname, lastname): 
    space = ' '
    full_name = firstname + space + lastname
    print(full_name)
print_fullname(firstname = 'Asabeneh', lastname = 'Yetayeh')

def add_two_numbers(num1, num2):
    total = num1 + num2
    return total
print(add_two_numbers(num2 = 3, num1 = 2))
print(add_two_numbers(10, 12))

# returning a boolean
def is_even(n):
    if n % 2 == 0:
        return True #return stops further execution of the function
    return False
print(is_even(10)) # True
print(is_even(7)) # False

# returning a list
def find_even_numbers(n):
    evens = []
    for i in range(n+1):
        if i % 2 == 0:
            evens.append(i)
    return evens
print(find_even_numbers(10))

# function with default parameters
def greetings(name = 'Peter'):
    message = name + ', welcome to Python!'
    return message 
print(greetings)
print(greetings(name = 'Asabeneh'))
print(greetings('Asabeneh'))

def generate_full_name(first_name = 'john', last_name = 'calzone'):
    space = ' '
    full_name = first_name + space + last_name
    return full_name
print(generate_full_name())
print(generate_full_name('David', 'Smith'))
print(generate_full_name(first_name = 'David', last_name = 'Smith'))

def calculate_age(birth_year, current_year = 2021):
    age = current_year - birth_year
    return age
print('Age: ', calculate_age(1821))
print('Age: ', calculate_age(birth_year = 1821, current_year = 2022))
print('Age: ', calculate_age(1821, 2022)) 
print('Age: ', calculate_age(2008))

def weight_of_object(mass, gravity = 9.81):
    weight = str(mass * gravity)+ 'N' # value has to be changed to a string first
    return weight
print('Weight of an object in Newtons: ', weight_of_object(100))
print('Weight of an object in Newtons on the surface of the moon: ', weight_of_object(100, 1.62))

# arbitrary number of arguments
# if we do not know th enumber of arguments we pass to our function, we can create a function which can take an arbitrary number of arguments by adding * before the parameter name
def sum_all_nums(*nums):
    total = 0 
    for num in nums:
        total += num # same as total = total + num
    return total
print(sum_all_nums(2,3,5)) # 10

def generate_groups(team, *args):
    print(team)
    for i in args:
        print(i)
generate_groups('Athletico Madrid', 'Javier Molina', 'Lee Kang In', 'Jonathan David', 'Alex Baena')

# dictionary unpacking
# you can call a function which has named arguments using a dictionary with matching key names
# you do so using **
def greet(name, location):
    print("Hi there", name, "how is the weather in", location, "?")
greet('Punxsatawney Phil', 'Punxsatawney')
greet('Jaden', 'New York')
greet(name = 'Samuel', location = 'Weekapaug, Rhode Island')

my_dict = {'name':'john','location':'Boston'}
greet(**my_dict)

# arbitrary number of named arguments
# you can define a function to accept an arbitrary number of named arguments
def arbitrary_named_args(**args):
    print("i received an arbitrary number of arguments, totaling", len(args))
    print("They are provided as a dictionary in my function:", type(args))
    print("Let's print them:")
    for k, v in args.items(): # this simply loops through every key-value pair in the dictionary
        print(" * key:", k, "value:", v)
# calling the function
arbitrary_named_args(
    first_name="Ethan",
    last_name="Kim",
    age="18",
    university="Penn"
)


person = {"name":"Ethan", "age":18}
for k, v in person.items():
    print(k, v)

# function as a parameter of another function
def square_number(n):
    return n ** n
def do_something(f, x):
    return f(x)
print(do_something(square_number, 3)) # 27

