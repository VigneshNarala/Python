# Set is an unordered collection of unique immutable ele
# Set Will not hold duplicates 
# Set ele are enclosed with in curly braces
# Set are mutable
# Sets support insertion deletion just like list
# Sets are not substriptable (sets are not indexed)
# You can only pass in *immutable* ele to set
# Which means it's possible to create a set of strings ,set of integers , or a set of floating point values,
# but its not possible to have a set of lists or even set of sets
# s = [10,20,30,40,10,20,40,50] #--> its having index and duplicates,and having a particular order
# print(type(s))
# v = {10,20,40,30,10} # --> its gives max and min and sum(if sets having integer)
# print(v)
# print(type(v))
# # set () function is used to convert any other iterable into a set
# m = set(s)
# print(m,type(m),len(m))
n = int(input())
s = set(map(int,input().split()))
print(s)