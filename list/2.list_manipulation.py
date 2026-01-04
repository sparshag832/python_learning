list=[1,2,4,5,6,7]

del list[3]    # to delete element at particular index
print(list)

list.append(9)   # to append element at the end of list
print(list)

list.insert(0,'c')   # insert element at particular index  , much slower than append and extend
print(list)

list.extend([6,4,7,8,4,2])  # to append multiple elements in the list
print(list)

del list       # to delete entire list
print(list)






ls=[1,2,4,5,7]

sl=['a','b']

ls.insert(0,sl)

print(ls)

mylist=[4,3,5,6,3]
print(mylist)

mylist.append(ls)
print(mylist)

sl.append('d')

print(mylist)


# all slicing and copying uses shallow copy , means they reference to the same object
