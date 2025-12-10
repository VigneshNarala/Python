#Bitwise operators
a = int(input("Enter the First Value:"))
b = int(input("Enter the Second Value:"))
print("Bitwise Operators:")
print("a&b:",a&b)
print("a|b:",a|b)
print("a^b:",a^b)
print("~a:",~a)
print("a<<1:",a<<1)
print("a>>1:",a>>1)
# Ternary operator
c = "a is Greater"if a>b else "B is Greater"
print("Ternary Operator")
print(c)
# MemberShip Operator
lst = [1,2,3,4]
key = 4
print("Membership Operators")
print(key in lst)
print(6 not in lst)
print(2 in lst)
# Indentity operator
a = [1,2,3,4]
b = a
c = a[2:3]
print("Identity operator")
print(a is b)
print(b is not a)
print(a is not c)
