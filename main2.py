#empty dictionary
my_dict = {}
#dictionary with integer keys
my_dict = {1:'apple', 2: 'ball'}
#dictionary with mixed keys 
my_dict= { 'name': 'Abeerah', 1:[2,4,3]}

my_dict= { 'name': 'Abeerah', 'age': 14}
#output Abeerah 
print(my_dict['name'])
print(my_dict.get('age'))

#update value
my_dict['age'] = 14
print(my_dict)
#add item 
my_dict['address']= 'Valelevu'
print(my_dict)
#remove particular element
my_dict.pop('age')
print(my_dict)
#acess a particular element
print("Address : ", my_dict.get('address'))
# remove all the elements
my_dict.clear()
print(my_dict)