# Reference address depends on the value not the variable
# If two variable contains same value then they reference to same object in memory

a=14
print(id(14))                   # id gives the reference address in memory
b=a
print(id(b))

b=24
print(id(b))

PI =6567892   # Constants in python are indicated by capital letter, they can be changed but ideally should not 
print(PI)

PI=98765
print(PI)
