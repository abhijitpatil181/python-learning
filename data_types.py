# Int
# Type int
# Whole numbers such as : 28,100,40

a=20

print(type(a),a);

# Floating Point
# Type float
# Numbers with decimal points such as : 3.14, 2.0, 100.0

b=3.14

print(type(b),b);

# String
# Type str
# Ordered sequence of characters : "abhijit", "python", "hello world"

a="abhijit"

print(type(a),a);

# List
# Type list
# Ordered sequence of objects : [1,2,3,4], ["abhijit", "python", "hello world"]

l=[20,3,14,"abhijit",{"age":38, "city":"pune"}]

print(type(l),l)

# Dictionaries
# Type dict
# Unordered collection of key-value pairs : {"name":"abhijit", "age":38}
d={"name":"abhijit", "age":38, "city":"pune"}

print(type(d),d)


# Tuples
# Type tuple
# ordered immutable sequence of objects : (3,"abhijit", 38), (1,2,3,4)
a=(3,"abhijit", 38)

print(type(a),a)

# Sets
# Type set
# Unordered collection of unique objects : {1,2,3,4}, {"abhijit", "python", "hello world"}
s={1,2,3,4,"abhijit", "python", "hello world"}

print(type(s),s)

# Boolean
# Type bool
# Logical value indicating True or False : True, False
b=True

print(type(b),b)




# Rules for assigning variable names in Python:
# can not start with a number
# there can be no spaces in variable names, use _ instead
# Its considered good practice to use lowercase letters for variable names
# Avoid using words that have special meaning in python like "list"  and "str" 


# Python uses dynamic typing 
#  This means you can reassign a variable to a different data types
# This makes Python very flexible in assigning data types , this is different than other languages that are statically types 

x=7
y=x
x=10
print(x,y)


