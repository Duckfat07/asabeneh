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
