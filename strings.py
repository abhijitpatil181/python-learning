# strings are the sequence of characters, using the syntax of either single quotes or double quotes.
# Because strings are ordered sequences, we can use indexing and slicing to grab subsections of the string.

# "hello"
# h   e   l   l   o
# 0   1   2   3   4 (indexing)
#-5  -4  -3  -2  -1 (reverse indexing )

# Slicing allows us grab subsections of multiple characters a 'slice' of the string.
# Syntax: string[start:end:step]
# start is the numerical index for the slice start.
# end is the index you will go up to (but not include).
# step is the size of the jump you make from one character to the next in your slice.


s="hello world"

print(len(s)) # length of the string

print(s[0]) # first character of the string

print(s[1:])

print(s[2:5]) 

print(s[1:7:2])


# string are immutable, meaning that once they are created, they cannot be changed.

# s[0] = "H" # this will raise an error because strings are immutable

# strings can be concatenated using the + operator and repeated using the * operator.
a="hel lo"
b="world"   

print(a+b) # concatenation
print(a*3) # repetition

a.upper() # convert to uppercase
print(a.split( )) # split the string into a list of words