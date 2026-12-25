# loops! for repetitive tasks
# two types: while loop, for loop

# while loop, executes a block of statements repeatedly until a given condition is satisfied
count = 0
while count < 5:
    print(count)
    count += 1
# prints from 0 to 4
# condition becomes false when the count is 5 

count = 0 
while count < 5:
    print(count)
    count += 1
else:
    print(count) 
# the above loop condition will be false when count is 5 and the loop stops
# execution starts the else statement, as a result 5 will be printed

# break: we use break when we like to get out of or stop the loop
count = 0 
while count < 5:
    print(count)
    count += 1
    if count == 3:
        break
# should only print 0 and 1 and 2
# stops when it reaches 3

# continue statement allows us to skip current iteration and continue with the next
count = 0 
while count < 5:
    if count ==3:
        count +=1
        continue
    print(count)
    count += 1
# only prints 0, 1, 2, and 4 (skips 3)

# for loops
# for loop on list
numbers = [0, 1, 2, 3, 4, 5]
for number in numbers: # number is a temporary name to refer to the list's items, valid only inside this loop
    print(number) # the numbers will be printed line by line from 0 to 5
# for loop on string
sport = 'soccer'
for letter in sport:
    print(letter) 
for i in range(len(sport)):
    print(sport[i])
# for loop on tuple
language = ('P', 'Y', 'T', 'H', 'O', 'N')
for letter in language:
    print(letter)

# for loop on dictionary
# dictionary
user = {
    'name':'john smith',
    'age': 45,
    'location': 'Tempe, AZ',
    'is_married':False
}
for key in user:
    print(key)

for key, value in user.items():
    print(key, value)

# for loops on a set
public_companies = {'3M', 'Salesforce', 'John Deere', 'Honeywell', 'Amgen'}
for company in public_companies:
    print(company)

numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        break

numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number ==3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print('loop\'s end')
print('outside the loop')

# range function
# used to return a list of numbers
# the range(start, end, step) takes three parameters, needs at least 1 argument
# by default starts from 0 and increment is 1
for number in range(11):
    print(number) # prints 0 to 10, not including 11
lst = list(range(11, 0, -2))
print(lst)

# nested for loop
user = {
    'name':'john smith',
    'age': 45,
    'location': 'Tempe, AZ',
    'is_married':False,
    'occupations':['plumber', 'HVAC', 'maintenance', 'pool guy']
}
for key in user:
    if key == 'occupations':
        for occupation in user['occupations']:
            print(occupation)

# for else
for number in range(11):
    print(number)
else:
    print('the loop stops at', number)

# pass
for number in range(6):
    pass
print(number) # output is 5

