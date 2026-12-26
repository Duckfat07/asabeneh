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
