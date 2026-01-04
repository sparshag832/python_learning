try:
    x=input("Enter First Number")
    y=int(input("Enter Second Number"))
    x=int(x)
except:
    print("Only Integer Input Allowed")
else:    
    sum=x+y
    print(sum)