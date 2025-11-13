my_dict = {
    'name': 'jhon',
    'age': 30,
    'city': 'New york',
    'job': 'Engineer'
    }
print("Dictionary items:",my_dict.items())
print("Name:",my_dict["name"])
print("Age:",my_dict["age"])
print("city:",my_dict.get('city'))
print("Salary:",my_dict.get('salary','key not found'))
print("number of items in the dictionary:",len(my_dict))
my_dict['age'] = 35
my_dict['job'] = 'data scientists'
print("updated dictionary:",my_dict)
