# in this file
def generate_full_name(firstname, lastname):
    return firstname + ' ' + lastname

def sum_two_nums(num1, num2):
    return num1 + num2


def person(**kwargs):
    for k, v in kwargs.items():
        print(k, v)

def person1(**kwargs):
    return kwargs
# you call person()
# python packages the arguments into a dictionary called kwargs
# return kwargs sends that dictionary back
# you store the returned dictionary in person_info
# now you can access its values using square brackets

def gravity(mass, a = 9.81):
    return mass * a 