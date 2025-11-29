my_dict = {
    'name':'kossy',
    'age': 20,
    'school':'Moringa',
    'country':'Kenya'
}

print(my_dict)
 

for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

#Write a function that takes a list of numbers and returns the maximum and minimum.
def maximum_minimum(numbers):
    max_num= max(numbers)
    min_num = min(numbers)
    return max_num, min_num
    
    