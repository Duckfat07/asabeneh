# conditionals
# conditional execution: a block of one or more statements will be executed if a certain expression is true
# repetitive execution: a block of one or more statements will be repetitively executed as long as a certain expression is true. In this section, we will cover if, else, elif statements. The comparison and logical operators in previous sections will be useful here.

a = 3
if a > 0:
    print('a is a positive number')

# if else, if condition is true the first block will be executed, if not the else condition will run
a = 3
if a < 0:
    print('a is a negative number')
else: 
    print('a is either 0 or a positive number')

# if elif else
# use elif when we have multiple conditions
a = 0
if a > 0:
    print('a is a positive number')
elif a < 0:
    print('a is a negative number')
else: 
    print('a is equal to 0')

# short hand
a = 6
print('a is positive') if a > 0 else print('a is negative')

# nested conditions
a = 0
if a > 0:
    if a % 2 == 0:
        print('a is positive and even integer')
    else: 
        print('a is a positive number')
elif a == 0:
    print('a is zero')
else:
    print('a is a negative number')
# alternative to writing nested conditiion by using logical operator and
# if condition and logical operators
a = 0
if a > 0 and a % 2 == 0:
    print('a is an even and positive integer')
elif a > 0 and a % 2 != 0:
    print('a is a positive integer')
elif a == 0:
    print('a is zero')
else: 
    print('a is negative')

# If and Or Logical Operators
user = 'James'
access_level = 3
if user == 'admin' or access_level >= 4:
    print('Access granted!')
else:
    print('Access denied!')

