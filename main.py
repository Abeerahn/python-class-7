lst =['sunflower', 'hibiscus', 'rose','lotus','marigold']
print("Length of list: ", len(lst))
print("First Element: " , lst[0])
print("Last Element:" , lst[-1])

lst.append('daffodil')
print("Updated List: ", lst)

lst.remove('lotus')
print("Updated List:", lst)

lst.sort()
print('updated List: ', lst)

lst.pop(1)
print("Updated List:", lst)

lst.reverse()
print("Reversed List:" , lst)

print("Multiplication on List:", lst)

lst=lst[:4]
print("Sliced list:", lst)

lst.clear()
print("Updated List:", lst)