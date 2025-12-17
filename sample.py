"""1) what is python?
A python is an popular programming language it was develped by guido van rosum in 1991 .it is used for web development on server side , data analysis, artificial intelligence, and scientific computing.
Python is a high-level, interpreted programming language known for its readability and versatility. It supports multiple programming paradigms, including procedural, object-oriented, and functional programming. Python is widely used in various fields such as web development, data analysis, artificial intelligence, scientific computing, and automation. 
Its extensive standard library and active community contribute to its popularity among developers.
"""
print("hello world")

"""2) comment?
A comment is used for more readability and understanding of the code.its help tester easily understand the code structure. It is not executed by the interpreter.
There are two types of comments in python:
# -> single line comment
{""" """}-> multi line comment"""

"""3) if u want to check python is installed in our system go to cmd type python --version
"""
""" 4) in code u can import sys it will displayed the version of python installed in your system"""
import sys
print(sys.version)

#5) which version are using ?
#i am using latest version of 3.13.1

"""5) What is a correct syntax to exit the Python command line interface?

A) exit()
B) stop()
c) end()
option:a) exit()"""

"""6) python indentation?
in other programming language indentation is used for readability only but in python indentation is used to define the to the spaces at the beginning of a line of code.

for example:

if x > 0:
    print("x is positive")
else:
    print("x is non-positive")"""


x=int(input("enter a number:"))
if x>0:
    print("x is positive")
else:
    print("x is non-positive")

"""7) what is variable?
A variable is nothing but the storing the data value in containers.it holding the values of integers,float,char,string,boolean etc.
It has dynamic typed language so no need to mentioned the data types its automatically asigned the value.
variable can also reassign/reused the values .variables are stored in memory location.variables are case sensitive 

uses of memory
1)memory are stored temporilay so we can access,modified the data

rules of creating variable
1)variable alow only numbers,letter and underscore not allowed special character
2)variable must begin with letter or underscore not number
3)variable are case sensitve

x=10

print("value of x:",x)
print(address of x:",id(x))
result:
value of x:10
address of x:9793376

python memory value created depends on object type and memory avaliabilty and internal memory management 

"""

x=5
y=3.4
z="sridhar"
a=True
b=False
c='s'
print(x)
print(y)
print(z)
print(a)
print(b)
print(c)

"""*) casting
casting is used to convert one data type to another data type.
for example:
x=5
y=3.4
z="sridhar"
x=int(y) # y is converted to int
y=float(x) # x is converted to float
z=str(x) # x is converted to string

"""
x=5
y=3.4
z="sridhar"
x=int(y) # y is converted to int
y=float(y) # x is converted to float
z=str(x) # x is converted to string
print(x)
print(y)
print(z)


"""9) what is type()?
A type() is used to check which data type of the variable.
for example:
x=5
y=3.4
print(type(x))
print(type(y))
output:
<class 'int'>
<class 'float'>
"""
x=5
y=3.4
print(type(x))
print(type(y))

a=5
A=5
print(a)
print(A)
"""10) True or False:
Variable names are not case-sensitive.
a = 5
# is the same as
A = 5

a) True
b) False
option:b)False
output:
5
5"""

"""11) what is the rules for writing variable name in code
1) variable name must start with a letter or underscore(_)
2) variable name not must start with a numbers
3) variable name contains only alph -numberic and character and underscope
4) variable has case sensitive example(Age,age,AGE three are different variables)
5) variable name should not be a keyword or reserved word."""

"""12) what is naming convention?
Naming conventions are a set of rules and guidelines for naming variables, functions, classes, and other identifiers in programming. 
They help improve code readability and maintainability by providing a consistent way to name elements in the codebase. 
Here are some common naming conventions in Python:
i)camel case
ii)pascal case
iii)snake case"""
"""camel case
each word except first,start with capital letter or except other words remaiing are capitals
for example:
    myVariableName = "Hello"
    myVariableName = "Hello"

pascal case
each word start with capital letter
for example:
    MyVariableName = "Hello"
snake case
each word is separated by underscore
for example:
    my_variable_name = "Hello"

"""

"""13) multiple value to multiple variable
x,y,z=5,3.4,"sridhar"
print(x)
print(y)
print(z)
"""
x,y,z=5,3.4,"sridhar"
print(x)
print(y)
print(z)

"""14) multiple value to single variable
x=y=z=5
print(x)
print(y)
print(z)
"""
x=y=z=5
print(x)
print(y)    
print(z)

"""15) unpacking collection
fruits=["apple","banana","cherry"]
x,y,z=fruits
print(x)
print(y)
print(z)
"""
fruits=["apple","banana","cherry"]
x,y,z=fruits
print(x)
print(y)
print(z)

"""example1:
x="sri"
y="dhar"
print(x+y)
output:
sridhar

example2:
x=5
y=8
print(x+y)
output:
13

example3:
x=5
y="sridhar"
print(x+y)
output:
TypeError: unsupported operand type(s) for +,-,/,%: 'int' and 'str'

example4:
x="sri"
y=5
print(x,y)
output:
sri 5
"""
x="sri"
y=5
print(x,y)

example5:
x="5"
y=4
print(x*y)
output:5555


"""16) Consider the following code:
print('Hello', 'World')
What will be the printed result?


a) Hello, World
b) Hello World
c) HelloWorld
option:b) Hello World

17)
Consider the following code:
a = 'Hello'
b = 'World'
print(a + b)
What will be the printed result?

a) a + b
b) Hello World
c) HelloWorld
option:c) HelloWorld
18)
Consider the following code:
x = 5
y = 3
print(x + y)
What will be the printed result?
a) 8
b) 53
c) 53
option:a) 8
"""

"""19)global variable
A variable that creates outside of an function is called global variable.
It can be accessed inside and outside of the function.
for example:
x=5
def myfunc():
    print(x)
myfunc()
output:
5

example 2:
Create a variable inside a function, with the same name as the global variable

x = "awesome"

def myfunc():
  x = "fantastic"
  print("Python is " + x)

myfunc()

print("Python is " + x)
output:
Python is fantastic
Python is awesome

example 3:
def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)
output:
Python is fantastic

EXAMPLE 4:
x = "awesome"

def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)
output:
Python is fantastic

"""
19)what is local variables?
A local variables can access only inside of the function
for example:
    x=5
    def fun():
        x=4//local
        print(x)
    fun()

legb


"""20) data types

A data type is a classification that specifies which type of value a variable can hold in programming.
Python has several built-in data types, including:
1) Numeric Types:
   - int: Integer values (e.g., 5, -10)
   - float: Floating-point numbers (e.g., 3.14, -0.5)
   - complex: Complex numbers (e.g., 2 + 3j)
2) Sequence Types:
    - str: String (e.g., "Hello, World!")
    - list: List (e.g., [1, 2, 3])
    - tuple: Tuple (e.g., (1, 2, 3))
3) Mapping Type:
    - dict: Dictionary (e.g., {"key": "value"})
4) Set Types:
    - set: Set (e.g., {1, 2, 3})
    - frozenset: Immutable set
5) Boolean Type:

    - bool: Boolean values (True or False)
6) Binary Types:
    - bytes: Immutable sequence of bytes
    - bytearray: Mutable sequence of bytes
    - memoryview: Memory view object
7) None Type:
    - NoneType: Represents the absence of a value (None)

8) text type:
---str
"""
x=10
y=3.4
z="sri"
a=True
b=False
c='s'
d=5+3j
e=["apple","banana","cherry"]#list
f=(1,2,3)#tuble
g={"name":"sri","age":25}#dict
h={1,2,3}#set
i=frozenset({1,2,3})#frozenset
j=bytearray(5)#bytearray
k=memoryview(bytes(5))#memoryview
l=None#none
print(x)
print(y)
print(z)
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
print(g)
print(h)
print(i)
print(j)
print(k)
print(l)

"""x = 35e3
y = 12E4
z = -87.7e100

print(type(x))
print(type(y))
print(type(z))

output:
<class 'float'>
<class 'float'>
<class 'float'>
"""
"""21) what is random number
in python there is no random function to generate the random number but we can use random module to generate the random number.
"""
import random
print(random.randint(1, 10)) # it will generate the random number between 1 to 10
print(random.random()) # it will generate the random number between 0 to 1
print(random.uniform(1, 10)) # it will generate the random number between 1 to 10
print(random.randrange(1, 10)) # it will generate the random number between 1 to 10
print(random.choice(["apple", "banana", "cherry"])) # it will generate the random choice from the list
print(random.sample(["apple", "banana", "cherry"], 2)) # it will generate the random sample from the list
print(random.shuffle(["apple", "banana", "cherry"])) # it will shuffle the list
print(random.seed(10)) # it will set the seed for the random number

"""
22) what is string?
A string is a sequence of characters enclosed in single quotes, double quotes, or triple quotes.
Strings are immutable, meaning they cannot be changed after creation.
Strings can contain letters, numbers, symbols, and whitespace characters.
"""
x="sri"
y='dhar'
z="""hello
world"""
print(x)
print(y)
print (z)

string and integers are immutable becuase if u want to value sridhar to arun it will change but it create new memory location
x="sridhar"
print(id(x))//1223344
y="arun"
print(id(y))//12232222223
"""23) string slicing
String slicing is a technique used to extract a portion of a string by specifying a range of indices.
It allows you to create a substring from an existing string without modifying the original string.
The syntax for string slicing is:
string[start:end:step]
where:  
- start: The starting index of the substring (inclusive).
- end: The ending index of the substring (exclusive).
- step: The step size (optional, defaults to 1).
"""
x="sri"
y="dhar"
z="hello world"
print(x[0]) # it will print the first character of the string//s
print(x[1]) # it will print the second character of the string//r
print(x[2]) # it will print the third character of the string//i
print(x[0:2]) # it will print the first two characters of the string//sr
print(x[0:3]) # it will print the first three characters of the string//sri
print(z[0:11])
print(z[0:5]) # it will print the first five characters of the string
print(z[0:5:3]) # it will print the first five characters of the string with step size 3//hl
print(z[0:11:2]) # it will print the first eleven characters of the string with step size 2//hlo
print(z[0:10])
b = "Hello, World!"
print(b[:5]) # it will print the first five characters of the string//hello
b = "Hello, World!"
print(b[2:]) # it will omit first two chanaracted and print remaining of the string//llo,world!
print(b[-3:])//ld!
print(b[:-3])//hello,wor
print(b[0:])//hello,world!
print(b[:0])//nothing as print
b = "Hello, World!"
print(b[-5:-2]) 
#output:orl

"""24) string methods
String methods are built-in functions that allow you to perform various operations on strings.
These methods can be used to manipulate, search, format, and analyze strings in Python.
Here are some commonly used string methods:
1) capitalize(): Capitalizes the first character of the string.
2) casefold(): Converts the string to lowercase.
3) center(width): Centers the string within a specified width.
4) count(substring): Counts the occurrences of a substring in the string.
5) endswith(suffix): Checks if the string ends with a specified suffix.
6) find(substring): Returns the index of the first occurrence of a substring in the string.
7) index(substring): Returns the index of the first occurrence of a substring in the string (raises an error if not found).
8) isalnum(): Checks if the string contains only alphanumeric characters.
9) isalpha(): Checks if the string contains only alphabetic characters.
10) isdigit(): Checks if the string contains only digits.
11) islower(): Checks if the string is in lowercase.
for example:"""
x="sri"
y="dhar"
z="hello world"
print(x.capitalize()) # it will capitalize the first character of the string
print(x.casefold() +"lowercase") # it will convert the string to lowercase
print(x.center(10) ) # it will center the string within a specified width
print(x.count("s") ) # it will count the occurrences of a substring in the string
print(x.endswith("i")) # it will check if the string ends with a specified suffix
print(x.find("s") ) # it will return the index of the first occurrence of a substring in the string
print(x.index("s")) # it will return the index of the first occurrence of a substring in the string
print(x.isalnum()) # it will check if the string contains only alphanumeric characters
print(x.isalpha()) # it will check if the string contains only alphabetic characters
print(x.isdigit()) # it will check if the string contains only digits
print(x.islower()) # it will check if the string is in lowercase
print(x.isupper()) # it will check if the string is in uppercase
print(x.join(y)) # it will join the string with the specified string
print(x.lstrip()) # it will remove the leading whitespace characters from the string
print(x.rstrip()) # it will remove the trailing whitespace characters from the string
print(x.strip()) # it will remove the leading  whitespace characters from the string begining of the string
for examples
x="    hello,    world"//output:hello,     world
print(x.split()) # it will split the string into a list of strings
print(x.split(" ")) # it will split the string into a list of strings with the specified separator
print(x.title()) # it will convert the string to title case
print(x.upper()) # it will convert the string to uppercase
print(x.lower()) # it will convert the string to lowercase

"""25) string formatting
String formatting is the process of creating a formatted string by inserting values into placeholders within a string.
There are several ways to format strings in Python:
1) f-strings (formatted string literals): Introduced in Python 3.6, f-strings allow you to embed expressions inside curly braces {} within a string prefixed with the letter 'f'.
2) str.format(): This method allows you to format strings using curly braces {} as placeholders and the format() method to replace them with values.
3) % operator: This is an older method of string formatting that uses the % operator to format strings.
4) Template strings: The string module provides a Template class that allows you to create strings with placeholders using the $ symbol.
"""
x="sri"
y="dhar"
z="hello world"
print(f"{x} {y}") # it will print the formatted string using f-strings
print("my name is {} {}".format(x,y)) # it will print the formatted string using str.format()
print("my name is %s %s" % (x,y)) # it will print the formatted string using % operator
print("my name is {x} {y}".format(x=x,y=y)) # it will print the formatted string using str.format()
print("my name is {0} {1}".format(x,y)) # it will print the formatted string using str.format()

"""26) string concatenation
String concatenation is the process of combining two or more strings into a single string.
In Python, you can concatenate strings using the + operator or the join() method.
Here are some examples of string concatenation:
1) Using the + operator:
x = "Hello"
y = "World"
z = x + " " + y  ///(" " this will give space for two string )
print(z)  # Output: Hello World
2) Using the join() method:
x = "Hello"
y = "World"
z = " ".join([x, y])
print(z)  # Output: Hello World
3) Using f-strings:
x = "Hello"
y = "World"
z = f"{x} {y}"
print(z)  # Output: Hello World
4) Using str.format():
x = "Hello"
y = "World"
z = "{} {}".format(x, y)
print(z)  # Output: Hello World"""

x = "Hello"
y = "World"
z = " ".join([x, y])
print(z)

"""27) string comparison
String comparison in Python is the process of comparing two or more strings to determine their relative order or equality.
Python provides several operators and methods for string comparison, including:
1) Comparison Operators:
   - ==: Checks if two strings are equal.
   - !=: Checks if two strings are not equal.
   - <, <=, >, >=: Compares the lexicographical order of two strings.
2) String Methods:
    - str.startswith(substring): Checks if the string starts with the specified substring.
    - str.endswith(substring): Checks if the string ends with the specified substring.
    - str.find(substring): Returns the index of the first occurrence of the substring (or -1 if not found).
    - str.index(substring): Similar to find(), but raises a ValueError if the substring is not found.
3) Example:
x = "apple"
y = "banana"
print(x == y)  # Output: False
print(x != y)  # Output: True
print(x < y)   # Output: True (lexicographically)
string comparision works using ascii code and unicose 
"a - z=97 to 122 and A-Z =65-90"
x=ord("Z")
print(x)
print(x > y)   # Output: False (lexicographically)
print(x.startswith("a"))  # Output: True
print(x.endswith("e"))    # Output: True
print(x.find("p"))  # Output: 1
print(x.index("p"))  # Output: 1
"""
"""28) string iteration
String iteration is the process of traversing through each character of a string one by one.
In Python, you can iterate over a string using loops, such as for loops or while loops.
Here are some examples of string iteration:
1) Using a for loop:
x = "Hello"
for char in x:
    print(char)
# Output:
# H
# e
# l
# l
# o
2) Using a while loop:
x = "Hello"
i = 0
while i < len(x):
    print(x[i])
    i += 1
# Output:
# H
# e
# l
# l
# o
3) Using list comprehension:
x = "Hello"
chars = [char for char in x]
print(chars)
# Output: ['H', 'e', 'l', 'l', 'o']

4) Using enumerate():
x = "Hello"
for index, char in enumerate(x):
    print(f"Index: {index}, Character: {char}")
# Output:
# Index: 0, Character: H
# Index: 1, Character: e
# Index: 2, Character: l
# Index: 3, Character: l
# Index: 4, Character: o
"""
x = "Hello"
for indexes, chars in enumerate(x):
    print(f"Index: {indexes}, Character: {chars}")
# Output:
"""what is enumerate do in this code?
The enumerate() function adds a counter to an iterable (like a string) and returns it as an enumerate object.
This allows you to loop over the iterable and have access to both the index and the value of each element.
In the example, enumerate(x) returns pairs of index and character for each character in the string "Hello"."
"""
"""29) string membership
String membership is the process of checking whether a substring or character exists within a string.
In Python, you can use the 'in' and 'not in' operators to check for membership.
Here are some examples of string membership:
1) Using 'in' operator:
x = "Hello"
y = "e"
print(y in x)  # Output: True
print("H" in x)  # Output: True
print("o" in x)  # Output: True

print("a" in x)  # Output: False
print("Hello" in x)  # Output: True
print("hello" in x)  # Output: False (case-sensitive)
2) Using 'not in' operator:
x = "Hello"
y = "e"
print(y not in x)  # Output: False
print("a" not in x)  # Output: True
print("H" not in x)  # Output: False
"""
"""30) string array
A string array is a collection of strings stored in an array-like structure.
In Python, you can create a string array using lists or NumPy arrays.
Here are some examples of creating and manipulating string arrays:
1) Using lists:
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # Output: apple
print(fruits[1])  # Output: banana
print(fruits[2])  # Output: cherry
fruits[0] = "orange"
print(fruits)  # Output: ['orange', 'banana', 'cherry']
2) Using NumPy arrays:

import numpy as np
fruits = np.array(["apple", "banana", "cherry"])
print(fruits[0])  # Output: apple
print(fruits[1])  # Output: banana
print(fruits[2])  # Output: cherry
fruits[0] = "orange"
print(fruits)  # Output: ['orange' 'banana' 'cherry']
3) Using string methods on arrays:  
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit.upper())  # Output: APPLE, BANANA, CHERRY
"""
a = "Hello, World!"
print(len(a))

"""31)Insert the correct keyword to check if the word 'free' is present in the text:

txt = 'The best things in life are free!'
if 'free'  txt:
  print('Yes, free is present in the text.')
a) in
b) is
c) not
option:a) in
output:
Yes, free is present in the text.
"""

"""modify strings"""
a=" Hello, World! "
print(a.upper()) # it will convert the string to uppercase
print(a.lower())
print(a.strip()) # it will remove the leading and trailing whitespace characters from the string
print(a.replace("H","h")) # it will replace the first character of the string with the specified character
print(a.split(",")) # it will split the string into a list of strings
print(a.split(" ")) # it will split the string into a list of strings with the specified separator
print(a.split(" ",2)) # it will split the string into a list of strings with the specified separator and maxsplit
print(a.split(" ",1)) # it will split the string into a list of strings with the specified separator and maxsplit
print(a.split(" ",0)) # it will split the string into a list of strings with the specified separator and maxsplit

"""string formatting
example1:
age=36
txt = "My name is John, and I am" + age
print(txt)
output:
TypeError: can only concatenate str (not "int") to str
example2:
age=36
txt = f "My name is John, and I am  {age}"
print(txt)
output:
My name is John, and I am 36
example3:
price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)
output:
The price is 59.00 dollars

What will be the result of the following code:
print(f'The price is {2 + 3} dollars')

a) The price is 23 dollars
b) The price is 5 dollars
c) The price is {2 + 3} dollars
d) The price is 6 dollars
option:b) The price is 5 dollarS
"""
#what is escape character?

#A escape character is nothing but the special character to add the special characters inside the string without breaking the line of code.
#print("He said "Hello" to me.")
#output:
#SyntaxError: invalid syntax 

print("He said \"Hello\" to me.")
#output:
#He said "Hello" to me.

print("He said \'Hello\' to me.")
#output:
#He said 'Hello' to me.

r"""Here are some common escape characters in Python:
1) \n: Newline (line break)
2) \t: Tab (horizontal tab)
3) \\: Backslash (to include a backslash in the string)
4) \': Single quote (to include a single quote in a string enclosed by single quotes)
5) \": Double quote (to include a double quote in a string enclosed by double quotes)
6) \r: Carriage return
7) \b: Backspace
8) \f: Form feed
9) \a: Bell/alert
10) \v: Vertical tab
11) \ooo: Octal value
12) \xhh: Hexadecimal value"""

"""34) what is string interpolation?
String interpolation is the process of inserting values or expressions into a string at specific placeholders.
It allows you to create dynamic strings by combining static text with variable values or expressions.

In Python, there are several ways to perform string interpolation:
1) f-strings (formatted string literals): Introduced in Python 3.6, f-strings allow you to embed expressions inside curly braces {} within a string prefixed with the letter 'f'.
2) str.format(): This method allows you to format strings using curly braces {} as placeholders and the format() method to replace them with values.
3) % operator: This is an older method of string formatting that uses the % operator to format strings.
4) Template strings: The string module provides a Template class that allows you to create strings with placeholders using the $ symbol.
"""

""" difference between string interpolation and string formatting
String interpolation and string formatting are both techniques used to create dynamic strings by inserting values or expressions into a string.
However, there are some differences between the two:
1) Syntax:
   - String interpolation: Uses f-strings (formatted string literals) or template strings with placeholders.
   - String formatting: Uses the str.format() method or the % operator for formatting.
2) Readability:

    - String interpolation: Generally more readable and concise, especially with f-strings.
    - String formatting: Can be less readable, especially with complex formatting.
3) Performance:

    - String interpolation: f-strings are faster than str.format() and % operator.
    - String formatting: str.format() and % operator can be slower than f-strings.
4) Compatibility:

    - String interpolation: f-strings are available in Python 3.6 and later.
    - String formatting: str.format() and % operator are available in all versions of Python.
5) Use cases:
    - String interpolation: Preferred for simple and concise string creation.
    - String formatting: Useful for complex formatting and older codebases.
"""
"""what is boolean ?
boolean is nothing but it comparing the two values and evalutes the expression and it return True or False.
for example:
x = 5
y = 3
print(x > y) # it will return True
print(x < y) # it will return False
print(x == y) # it will return False
print(x != y) # it will return True
print(x >= y) # it will return True
print(x <= y) # it will return False
print(x is y) # it will return False
print(x is not y) # it will return True
"""
"""35) boolean operators
Boolean operators are used to perform logical operations on boolean values (True or False).
In Python, there are three main boolean operators:
1) and: Returns True if both operands are True, otherwise returns False.
2) or: Returns True if at least one operand is True, otherwise returns False.
3) not: Returns True if the operand is False, otherwise returns False.
Here are some examples of using boolean operators:
x = True
y = False
print(x and y)  # Output: False
print(x or y)   # Output: True
print(not x)    # Output: False
print(not y)    # Output: True
print(x and True)  # Output: True
print(x or False)  # Output: True
print(y and False)  # Output: False
print(y or True)   # Output: True
print(x and (y or True))  # Output: True
print(x or (y and False))  # Output: True
"""
"""36) boolean expressions
Boolean expressions are expressions that evaluate to either True or False.
They are often used in conditional statements, loops, and logical operations.
Boolean expressions can be created using comparison operators, logical operators, and boolean values.
Here are some examples of boolean expressions:
x = 5
y = 3
print(x > y)  # Output: True
print(x < y)  # Output: False
print(x == y)  # Output: False
print(x != y)  # Output: True
print(x >= y)  # Output: True
print(x <= y)  # Output: False
print(x is y)  # Output: False
print(x is not y)  # Output: True
print(x > y and x != y)  # Output: True
print(x < y or x == y)  # Output: False
print(not (x > y))  # Output: False 
print(x > y and (x != y or x == y))  # Output: True
print(x < y and (x != y or x == y))  # Output: False
print(x > y or (x != y and x == y))  # Output: True
print(x < y or (x != y and x == y))  # Output: False
"""
"""37) boolean data types
Boolean data types are a fundamental data type in programming that can have only two possible values: True or False.
In Python, the boolean data type is represented by the built-in bool class.
y" (evaluating to False). For example, non-empty strings, non-zero numbers, and non-empty collections are truthy, while empty strings, zero numbers, and empty collections are falsy.
"""
"""boolean is nothing but the fundamental data types in programming language that can have only two possible values: True or False.and it checks the expression and their values.
"""
"""what is an operator?
An operator is a symbol that performs operations on one or more operands (values or variables).

what is an operands/operation
it process or action performed using an operator
Operators are used to manipulate data and variables in programming languages.
In Python, there are several types of operators:
1) Arithmetic operators: Used for mathematical operations (e.g., +, -, *, /, %, **).
2) Comparison operators: Used to compare values (e.g., ==, !=, <, >, <=, >=).
3) Logical operators: Used for logical operations (e.g., and, or, not).
4) Assignment operators: Used to assign values to variables (e.g., =, +=, -=, *=, /=).
5) Bitwise operators: Used for bit-level operations (e.g., &, |, ^, ~, <<, >>).
6) Membership operators: Used to check membership in sequences (e.g., in, not in).
7) Identity operators: Used to check the identity of objects (e.g., is, is not).
8) Ternary operator: A shorthand way to write an if-else statement (e.g., value_if_true if condition else value_if_false).
"""
"""38) arithmetic operators
Arithmetic operators are used to perform mathematical operations on numeric values.
In Python, the following arithmetic operators are commonly used:
1) Addition (+): Adds two numbers together.
2) Subtraction (-): Subtracts one number from another.
3) Multiplication (*): Multiplies two numbers together.
4) Division (/): Divides one number by another (returns a float).
5) Floor Division (//): Divides one number by another and returns the largest integer less than or equal to the result.
6) Modulus (%): Returns the remainder of the division of one number by another.
7) Exponentiation (**): Raises one number to the power of another.
Here are some examples of arithmetic operators in Python:
x = 10
y = 3
print(x + y)  # Output: 13
print(x - y)  # Output: 7
print(x * y)  # Output: 30
print(x / y)  # Output: 3.3333333333333335

print(x // y)  # Output: 3
print(x % y)  # Output: 1
print(x ** y)  # Output: 1000
"""
"""comparison operators
Comparison operators are used to compare two values and return a boolean result (True or False).
In Python, the following comparison operators are commonly used:    
1) Equal to (==): Checks if two values are equal.
2) Not equal to (!=): Checks if two values are not equal.
3) Greater than (>): Checks if the left value is greater than the right value.
4) Less than (<): Checks if the left value is less than the right value.
5) Greater than or equal to (>=): Checks if the left value is greater than or equal to the right value.

6) Less than or equal to (<=): Checks if the left value is less than or equal to the right value.
Here are some examples of comparison operators in Python:
x = 10
y = 5
print(x == y)  # Output: False
print(x != y)  # Output: True
print(x > y)   # Output: True

what is logical operators

Logical operators are used to perform logical operations on boolean values (True or False).
In Python, the following logical operators are commonly used:
1) and: Returns True if both operands are True, otherwise returns False.
2) or: Returns True if at least one operand is True, otherwise returns False.
3) not: Returns True if the operand is False, otherwise returns False.
Here are some examples of logical operators in Python:
x = True
y = False
print(x and y)  # Output: False
print(x or y)   # Output: True
print(not x)    # Output: False
print(not y)    # Output: True

what is assignment operator?
Assignment operators are used to assign values to variables.
In Python, the following assignment operators are commonly used:
1) =: Assigns the right operand's value to the left operand.
2) +=: Adds the right operand's value to the left operand and assigns the result to the left operand.
3) -=: Subtracts the right operand's value from the left operand and assigns the result to the left operand.
4) *=: Multiplies the left operand by the right operand and assigns the result to the left operand.
5) /=: Divides the left operand by the right operand and assigns the result to the left operand.
6) //=: Performs floor division on the left operand by the right operand and assigns the result to the left operand.
7) %= : Performs modulus operation on the left operand by the right operand and assigns the result to the left operand.
8) **=: Raises the left operand to the power of the right operand and assigns the result to the left operand.
9) &=: Performs bitwise AND operation on the left operand by the right operand and assigns the result to the left operand.
10) |=: Performs bitwise OR operation on the left operand by the right operand and assigns the result to the left operand.
11) ^=: Performs bitwise XOR operation on the left operand by the right operand and assigns the result to the left operand.
12) >>=: Performs right shift operation on the left operand by the right operand and assigns the result to the left operand.
13) <<=: Performs left shift operation on the left operand by the right operand and assigns the result to the left operand.
Here are some examples of assignment operators in Python:
x = 10
y = 5
x += y  # x = x + y
print(x)  # Output: 15
x -= y  # x = x - y
print(x)  # Output: 10
x *= y  # x = x * y
print(x)  # Output: 50
x /= y  # x = x / y
print(x)  # Output: 10.0
x //= y  # x = x // y
print(x)  # Output: 2.0
x %= y  # x = x % y
print(x)  # Output: 0.0
x **= y  # x = x ** y
print(x)  # Output: 0.0
x &= y  # x = x & y
print(x)  # Output: 0
x |= y  # x = x | y
print(x)  # Output: 5

what is membership operator?
Membership operators are used to check if a value is present in a sequence (like a list, tuple, string, or dictionary).
In Python, the following membership operators are commonly used:
1) in: Returns True if the value is found in the sequence, otherwise returns False.
2) not in: Returns True if the value is not found in the sequence, otherwise returns False.
Here are some examples of membership operators in Python:
x = "Hello, World!"
y = "Hello"
print(y in x)  # Output: True
print("H" in x)  # Output: True
print("o" in x)  # Output: True
print("a" in x)  # Output: False
print("Hello" in x)  # Output: True
print("hello" in x)  # Output: False (case-sensitive)
print(y not in x)  # Output: False
print("a" not in x)  # Output: True
print("H" not in x)  # Output: False
"""
"""39) identity operator
Identity operators are used to check if two variables point to the same object in memory.
In Python, the following identity operators are commonly used:
1) is: Returns True if both operands refer to the same object, otherwise returns False.
2) is not: Returns True if both operands do not refer to the same object, otherwise returns False.
Here are some examples of identity operators in Python:
x = [1, 2, 3]
y = x
z = [1, 2, 3]
print(x is y)  # Output: True (x and y refer to the same object)
print(x is z)  # Output: False (x and z refer to different objects)
print(x is not y)  # Output: False
print(x is not z)  # Output: True
"""
"""40) ternary operator
A ternary operator is a shorthand way to write an if-else statement in a single line.
It is often used to assign a value based on a condition.
The syntax for the ternary operator in Python is:
value_if_true if condition else value_if_false
Here are some examples of using the ternary operator in Python:
x = 10
y = 5
result = "x is greater" if x > y else "y is greater"
print(result)  # Output: x is greater
x = 5
y = 10
result = "x is greater" if x > y else "y is greater"
print(result)  # Output: y is greater

difference between operator and operand
An operator is a symbol that performs operations on one or more operands (values or variables).
An operand is a value or variable on which the operator performs the operation.
For example, in the expression x + y:
- '+' is the operator (addition operator).
- 'x' and 'y' are the operands (the values being added).
"""
"""41) precedence of operators
Operator precedence determines the order in which operators are evaluated in an expression.
In Python, the following is the order of precedence from highest to lowest:
1) Parentheses ( )
2) Exponentiation (**)
3) Unary plus and minus (+x, -x)
4) Multiplication, Division, Floor Division, and Modulus (*, /, //, %)
5) Addition and Subtraction (+, -)
6) Bitwise Shift Operators (<<, >>)
7) Bitwise AND (&)
8) Bitwise XOR (^)
9) Bitwise OR (|)
10) Comparison Operators (<, <=, >, >=, ==, !=)
11) Identity Operators (is, is not)
12) Membership Operators (in, not in)
13) Logical NOT (not)
14) Logical AND (and)
15) Logical OR (or)
16) Assignment Operators (=, +=, -=, etc.)
17) Conditional Expressions (if-else)
18) Lambda Expressions (lambda)
"""
operator precedence

** highest right to left
*,/,//,% next left to right
+,- lower left to right 
"""42) operator overloading
operator overloading is nothing but the giving special meanining to standard operator (+,-,* etc) when they uses class and object .
above mentions all are methods
1) __add__(self, other): Overloads the + operator.
2) __sub__(self, other): Overloads the - operator.
3) __mul__(self, other): Overloads the * operator.
4) __truediv__(self, other): Overloads the / operator.
5) __floordiv__(self, other): Overloads the // operator.
6) __mod__(self, other): Overloads the % operator.
7) __pow__(self, other): Overloads the ** operator.
8) __eq__(self, other): Overloads the == operator.
9) __ne__(self, other): Overloads the != operator.
10) __lt__(self, other): Overloads the < operator.
11) __le__(self, other): Overloads the <= operator.
12) __gt__(self, other): Overloads the > operator.
13) __ge__(self, other): Overloads the >= operator.
14) __str__(self): Overloads the str() function (string representation).
15) __repr__(self): Overloads the repr() function (official string representation).
16) __len__(self): Overloads the len() function (length of the object).
17) __getitem__(self, key): Overloads the indexing operator [].
18) __setitem__(self, key, value): Overloads the assignment operator [].
19) __delitem__(self, key): Overloads the deletion operator [].
20) __call__(self, *args, **kwargs): Overloads the function call operator ().
"""


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"
v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2
v4 = v1 - v2
v5 = v1 * 2
print(v3)  # Output: Vector(6, 8)
print(v4)  # Output: Vector(-2, -2)
print(v5)  # Output: Vector(4, 6)

what is operator overriding?
A operator overriding is nothing but the child class replace the method from the parent class (same name,same purpose but different behaviour)
for example:
class animal:
    def speak(self):
        return "animals making sound"
class dog(animal)://this is overriding
    def speak(self):
        return "bark"
class cat(animal):
    def speak(self):
        return "meow"

a=animal()
d=dog()
c=cat()
print(a.speak())
print(d.speak())
print(c.speak())
"""what is bitwise operators
Bitwise operators are used to perform operations on individual bits of binary numbers.
In Python, the following bitwise operators are commonly used:
1) Bitwise AND (&): Performs a bitwise AND operation on two numbers.
2) Bitwise OR (|): Performs a bitwise OR operation on two numbers.
3) Bitwise XOR (^): Performs a bitwise XOR operation on two numbers.
4) Bitwise NOT (~): Performs a bitwise NOT operation on a number (inverts the bits).
5) Left Shift (<<): Shifts the bits of a number to the left by a specified number of positions.
6) Right Shift (>>): Shifts the bits of a number to the right by a specified number of positions.
Here are some examples of bitwise operators in Python:
x = 5  # Binary: 0101
y = 3  # Binary: 0011
print(x & y)  # Output: 1 (Binary: 0001)
print(x | y)  # Output: 7 (Binary: 0111)
print(x ^ y)  # Output: 6 (Binary: 0110)
print(~x)  # Output: -6 (Binary: 1010)
print(x << 1)  # Output: 10 (Binary: 1010)
print(x >> 1)  # Output: 2 (Binary: 0010)
"""
"""what is bitwise AND operator
The bitwise AND operator (&) is a binary operator that performs a bitwise AND operation on two numbers.
It compares each bit of the two numbers and returns a new number where each bit is set to 1 if both corresponding bits of the operands are 1, otherwise it is set to 0.
For example:
x = 5  # Binary: 0101
y = 3  # Binary: 0011
result = x & y  # Binary: 0001
print(result)  # Output: 1 (Binary: 0001)
"""
"""
✅ 1. Bitwise AND (&)
Returns  if both bits are 1, else 0.


a = 5     1# 0101
b = 3     # 0011
print(a & b)  # 0001 → Output: 1
✅ 2. Bitwise OR (|)
Returns 1 if any one of the bits is 1.


a = 5     # 0101
b = 3     # 0011
print(a | b)  # 0111 → Output: 7
✅ 3. Bitwise XOR (^)
Returns 1 if the bits are different, else 0.


a = 5     # 0101
b = 3     # 0011
print(a ^ b)  # 0110 → Output: 6
✅ 4. Bitwise NOT (~)
Flips all bits (1 becomes 0, and 0 becomes 1)

In Python, it also changes the sign of the number


a = 5     # 0101
print(~a)     # Output: -6 (because ~5 = -5 - 1)
✅ 5. Left Shift (<<)
Shifts bits to the left, adds 0s on the right

Each shift is like multiplying by 2


a = 5     # 0101
print(a << 1)  # 1010 → Output: 10
✅ 6. Right Shift (>>)
Shifts bits to the right, removes bits from the right

Each shift is like dividing by 2


a = 5     # 0101
print(a >> 1)  # 0010 → Output: 2

"""
"""
what is list?
A list is a built-in data type in Python that allows you to store a collection of items in a single variable.
Lists are ordered, mutable (changeable), and can contain duplicate elements.
Lists can store items of different data types, including numbers, strings, and other lists.
Here are some key features of lists in Python:
1) Ordered: The items in a list have a defined order, and the order is maintained.
2) Mutable: You can change, add, or remove items from a list after it has been created.
3) Allows duplicates: Lists can contain multiple occurrences of the same item.
4) Dynamic size: Lists can grow or shrink in size as items are added or removed.
5) Can contain mixed data types: Lists can store items of different data types.
"""
X=["APPLE","BANANA","CARROT",1,1]
print(X)
#access the list items
print(X[0]) # it will print the first item of the list
#length of the list items
print(len(X)) # it will print the length of the list
#type of the list items
print(type(X))
print(X[1:4])
print(X[-1])
print(X[:3])
print(X[3:])
print(X[:-3])
print(  X[-3:])
#change the list items
X[1]="mango"
print(X[1])
#add the list items
X.append("orange")
print(X)
X.insert(1,"kiwi")
print(X)
#combined the two list
Y=["grape","peach"]
X.extend(Y)
print(X)
z=("water","melon")
Y.extend(z)
print(Y)

#remove the list items
X.remove("orange")
print(X)
X.pop(1)
print(X)
X.pop()
print(X)
X.pop()#removing the last elements if u not mentioned any values
print(X)
#clear the list items
X.clear()
print(X)
#delete the list items
"""del X
print(X)
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
#    print(X)
#NameError: name 'X' is not defined"""
#list constructor
#The list() constructor can also be used to create a list.
X = list(("apple", "banana", "cherry"))
print(X)
#output:
#['apple', 'banana', 'cherry']
#list comprehension

#loop list
X = ["apple", "banana", "cherry"]
for i in X:
    print(i)
#output:
#apple
#banana
#cherry

for i in range(len(X)):
    print(X[i])
#output:
#apple
#banana
#cherry

i=0
while i < len(X):
    print(X[i])
    i += 1
#output:
#apple
#banana
#cherry

#list comprehension
X = ["apple", "banana", "cherry"]
Y = [i for i in X if "a" in i]
print(Y)

for i in x:
    if "a" in i:
        Y.append(i)
print(Y)    
    
#output:
#['apple', 'banana']
#list methods
X = ["apple", "banana", "cherry"]
X.append("orange")
print(X)
#output:
#['apple', 'banana', 'cherry', 'orange']
X.extend(["kiwi", "mango"])
print(X)
#output:
#['apple', 'banana', 'cherry', 'orange', 'kiwi', 'mango']
X.insert(1, "grape")
print(X)
X.sort()
print(f"sorting the order{X}")
X.sort(reverse=True)
print(f"sorting reverse the order{X}")
X.reverse()
print(f"reversing the order{X}")

#output:
#['apple', 'grape', 'banana', 'cherry', 'orange', 'kiwi', 'mango']
X.remove("banana")
print(X)
#output:
#['apple', 'grape', 'cherry', 'orange', 'kiwi', 'mango']
X.pop(2)
print(X)
#output:
"""What is a correct syntax for looping through the items of a list?

a) print(x) for x in ['apple', 'banana', 'cherry']
b) [print(x) for x in ['apple', 'banana', 'cherry']]
c) for x in ['apple', 'banana', 'cherry'] print(x)

option:b) [print(x) for x in ['apple', 'banana', 'cherry']]
output:
apple
banana
cherry

2) fruits = ['apple', 'banana', 'cherry']
newlist = [x for x in fruits if x == 'banana']
What will be the value of newlist?

a) ['apple', 'cherry']
b) ['banana']
c) True
option:b) ['banana']
Consider the following code:
fruits = ['apple', 'banana', 'cherry']
newlist = ['apple' for x in fruits]

3)What will be the value of newlist?

a) ['apple', 'apple', 'apple']
b) ['apple']
c) True
option:a) ['apple', 'apple', 'apple']

"""
"""copy the list
X = ["apple", "banana", "cherry"]
Y = X.copy()
print(Y)
#output:
#['apple', 'banana', 'cherry']
#copy the list
X = ["apple", "banana", "cherry"]
Y = list(X)
print(Y)
#output:
#['apple', 'banana', 'cherry']
#copy the list
X = ["apple", "banana", "cherry"]
Y = X[:]
print(Y)
#output:
#['apple', 'banana', 'cherry']

"""
"""join the list
X = ["apple", "banana", "cherry"]
Y = ",".join(X)
print(Y)
#output:
#apple,banana,cherry
#join the list
X = ["apple", "banana", "cherry"]
Y = " ".join(X)
print(Y)
#output:
#apple banana cherry

# join the two list
X = ["apple", "banana", "cherry"]
Y = ["kiwi", "mango"]
Z = X + Y
print(Z)

#output:
#apple,banana,cherry,kiwi,mango
#join the two list
X = ["apple", "banana", "cherry"]
Y = ["kiwi", "mango"]
X.extend(Y)
print(X)

#output:
#None
#join the two list
X = ["apple", "banana", "cherry"]
Y = ["kiwi", "mango"]
X.append(Y)
print(X)
#output:
#None
"""
X = ["apple", "banana", "cherry"]
Y = ["kiwi", "mango"]
X.extend(Y)
print(X)

X = ["apple", "banana", "cherry"]
Y = ["kiwi", "mango"]
X.append(Y)
print(X)

"""
What is tuples?
A tuple is a built-in data type in Python that allows you to store a collection of items in a single variable.
Tuples are ordered, immutable (unchangeable), and can contain duplicate elements.
Tuples can store items of different data types, including numbers, strings, and other tuples.
Here are some key features of tuples in Python:
1) Ordered: The items in a tuple have a defined order, and the order is maintained.
2) Immutable: You cannot change, add, or remove items from a tuple after it has been created.
3) Allows duplicates: Tuples can contain multiple occurrences of the same item.
4) Dynamic size: Tuples can grow or shrink in size as items are added or removed.
5) Can contain mixed data types: Tuples can store items of different data types.
"""
#creating a tuple
X = ("apple", "banana", "cherry")
print(X)
#output:
#('apple', 'banana', 'cherry')
#accessing the tuple items
print(X[0]) # it will print the first item of the tuple
#output:
#apple
#length of tuple
print(len(X)) # it will print the length of the tuple
#output:
#3

#type of tuple from the tuple
print(type(X)) # it will print the type of the tuple
#output:
#<class 'tuple'>

con = ("apple",)
print(type(con))

#NOT a tuple
con = ("apple")
print(type(con))

x=("apple", "banana", "cherry",1,1,"male")
print(x)

#update the list
x=("apple", "banana", "cherry")
y=list(x)
y[0]="orange"
x=tuple(y)
print(x)
#output:
#('orange', 'banana', 'cherry')

#insert the list
x=("apple", "banana", "cherry")
y=list(x)
y.append("orange")
x=tuple(y)
print(x)

#remove the list
x=("apple", "banana", "cherry")
y=list(x)
y.remove("banana")
x=tuple(y)
print(x)
#output:
#('apple', 'cherry')

#remove the last item
x=("apple", "banana", "cherry")
y=list(x)
y.pop()
x=tuple(y)
print(x)
#output:
#('apple', 'banana')

#clear the tuple item
x=("apple", "banana", "cherry")
y=list(x)
y.clear()
x=tuple(y)
print(x)
#output:
#()

#delete the tuple from the index of 2
x=("apple", "banana", "cherry")
y=list(x)
y.pop(2)
x=tuple(y)
print(x)
#output:
#('apple', 'banana')
"""
#delete the tuple
x=("apple", "banana", "cherry")
del x
print(x)
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
#    print(x)
#NameError: name 'x' is not defined
#tuple constructor"""

"""unpack tuple
x = ("apple", "banana", "cherry")
n,y, z = x
print(n)
print(y)
print(z)
#output:
#apple
#banana
#cherry

"""
""" using asterisk
x = ("apple", "banana", "cherry", "orange")
n, *y ,z= x
print(n)
print(y)
print(z)
#output:
#apple
#['banana', 'cherry']
#orange
"""
"""tuple constructor
X = tuple(("apple", "banana", "cherry"))
print(X)
#output:
#('apple', 'banana', 'cherry')
"""

"""loop tuple
x=("apple", "banana", "cherry")
for i in x:
    print(i)
#output:
#apple
#banana
#cherry

x=("apple", "banana", "cherry")
for i in range(len(x)):
    print(x[i])

#output:
#apple
#banana
#cherry

x=("apple", "banana", "cherry")
i=0
while(i<len(x)):
    print(x[i])
    i=i+1
#output:
#apple
#banana
#cherry

for i in("apple", "banana", "cherry"):
    print(i)
#output:
#apple
#banana
#cherry
"""

"""tuple comprehension
x = ("apple", "banana", "cherry")
y = tuple(i for i in x if "a" in i)
print(y)
#output:
#('apple', 'banana')
"""

"""join the tuple from the tuple
x = ("apple", "banana", "cherry")
y = ",".join(x)
print(y)
#output:
#apple,banana,cherry

#join the tuple from the tuple
x = ("apple", "banana", "cherry")
y = " ".join(x)
print(y)
#output:
#apple banana cherry

#join the two tuple
x = ("apple", "banana", "cherry")
y = ("kiwi", "mango")
z = x + y
print(z)
#output:
#('apple', 'banana', 'cherry', 'kiwi', 'mango')

#multiply the tuple
x= ("apple", "banana", "cherry")
y=x*2
print(y)
#output:
#('apple', 'banana', 'cherry', 'apple', 'banana', 'cherry')

"""
"""what is set?
A set is a built-in data type in Python that allows you to store a collection of unique items in a single variable.
Sets are unordered, mutable (changeable), and do not allow duplicate elements.
Sets can store items of different data types, including numbers, strings, and other sets.
Here are some key features of sets in Python:
1) Unordered: The items in a set do not have a defined order, and the order may change.
2) Mutable: You can change, add, or remove items from a set after it has been created.
3) No duplicates: Sets do not allow multiple occurrences of the same item.
4) Dynamic size: Sets can grow or shrink in size as items are added or removed.
5) Can contain mixed data types: Sets can store items of different data types.
"""
#creating a set
X = {"apple", "banana", "cherry"}
print(X)
#output:
#{'banana', 'apple', 'cherry'}

x={"apple","banana","cherry","apple"}
print(x)
#output:
#{'banana', 'apple', 'cherry'}

#accessing the set items
#you cannot access the set items by index or key
x={"apple", "banana", "cherry"}
#print(x[0])
#TypeError: 'set' object is not subscriptable

#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
#    print(X[0])
#TypeError: 'set' object is not subscriptable

#length of the set
x={"apple", "banana", "cherry"}
print(len(x)) # it will print the length of the set
#output:
#3

#type of the set
x={"apple", "banana", "cherry"}
print(type(x)) # it will print the type of the set
#output:
#<class 'set'>

#creating a set from the list
x = ["apple", "banana", "cherry"]
y = set(x)
print(y)
#output:
#{'banana', 'apple', 'cherry'}
#creating a set from the tuple
x = ("apple", "banana", "cherry")
y = set(x)
print(y)
#output:
#{'banana', 'apple', 'cherry'}
#creating a set from the string
x = "apple"
y = set(x)
print(y)
#output:
#{'e', 'l', 'p', 'a'}
#creating a set from the dictionary
x = {"name": "apple", "age": 5}
y = set(x)
print(y)
#output:
#{'name', 'age'}
#creating a set from the range
x = range(5)
y = set(x)
print(y)
#output:
#{0, 1, 2, 3, 4}
#creating a set from the frozenset
x = frozenset({"apple", "banana", "cherry"})
y = set(x)
print(y)
#output:
#{'banana', 'apple', 'cherry'}

"""thisset = {'apple', 'banana', 'cherry'}
print('banana' not in thisset)
What will be the printed result?

a) True
b) False
c) {'apple', 'cherry'}
options b)# False

thisset = {'apple', 'banana', 'cherry'}
print('banana' in thisset)
What will be the printed result?
a) True
b) False
c) {'apple', 'cherry'}
options a)# True
"""
"""add the set items
x = {"apple", "banana", "cherry"}
x.add("orange")
print(x)
#output:
#{'banana', 'orange', 'apple', 'cherry'}

#remove the set items
x = {"apple", "banana", "cherry"}
x.remove("banana")
print(x)
#output:
#{'apple', 'cherry'}

x={"apple", "banana", "cherry"}
y={"kiwi", "mango"}
x.update(y)
print(x)
#output:
#{'banana', 'kiwi', 'apple', 'mango', 'cherry'}

x={"apple", "banana", "cherry"}
y=["kiwi", "mango"]
x.update(y)
print(x)
#output:
#{'banana', 'kiwi', 'apple', 'mango', 'cherry'}

x={"apple", "banana", "cherry"}
x.discard("banana")
print(x)
#output:
#{'apple', 'cherry'}

x={"apple", "banana", "cherry"}
x.pop()
print(x)
#output:
#{'banana', 'cherry'}

x={"apple", "banana", "cherry"}
x.pop("banana")
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
#    x.pop("banana")
#TypeError: pop() takes no arguments (1 given)
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>

x={"apple", "banana", "cherry"}
x.pop(2)
print(x)
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
#    x.pop(2)

x={"apple", "banana", "cherry"}
x.clear()
print(x)
#output:
#set()

#delete the set
x={"apple", "banana", "cherry"}
del x
print(x)

#output:
#Traceback (most recent call last):

"""
#loop from thew set
x={"apple", "banana", "cherry"}
for i in x:
    print(i)
#output:
#banana
#apple
#cherry
"""
x={"apple", "banana", "cherry"}
for i in range(len(x)):
    print(x[i])
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
#    print(x[i])
#TypeError: 'set' object is not subscriptable
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
#    print(x[i])


x={"apple", "banana", "cherry"}
i=0
while(i<len(x)):
    print(x[i])
    i=i+1
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>

"""
#join sets(union)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "mango"}
z = x.union(y)
print(z)
#output:
#{'banana', 'kiwi', 'apple', 'mango', 'cherry'}

x={"apple", "banana", "cherry"}
y={"kiwi", "mango"}
z = x | y
print(z)
#output:
#{'banana', 'kiwi', 'apple', 'mango', 'cherry'}

#join sets(update)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "mango"}
x.update(y)
print(x)
#output:
#{'banana', 'kiwi', 'apple', 'mango', 'cherry'}

#join sets(intersection)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
z = x.intersection(y)
print(z)
#output:
#{'banana'}

x={"apple", "banana", "cherry"}
y={"kiwi", "banana"}
z = x & y
print(z)
#output:
#{'banana'}


#join sets(intersection_update)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
x.intersection_update(y)
print(x)
#output:
#{'banana'}

#join sets(difference)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
z = x.difference(y)
print(z)
#output:
#{'cherry', 'apple'}

#join sets(difference_update)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
x.difference_update(y)
print(x)
#output:
#{'cherry', 'apple'}

#join sets(symmetric_difference)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
z = x.symmetric_difference(y)
print(z)
#output:
#{'kiwi', 'cherry', 'apple'}

#join sets(symmetric_difference_update)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
x.symmetric_difference_update(y)
print(x)
#output:
#{'cherry', 'kiwi', 'apple'}

#join sets(issubset)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
print(x.issubset(y))
#output:
#False
#join sets(issuperset)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
print(x.issuperset(y))
#output:
#False

#join sets(isdisjoint)
x = {"apple", "banana", "cherry"}
y = {"kiwi", "banana"}
print(x.isdisjoint(y))
#output:
#False

#join sets(copy)
x = {"apple", "banana", "cherry"}
y = x.copy()
print(y)
#output:
#{'chery','apple','banana'}

#join sets(frozenset)
x = {"apple", "banana", "cherry"}
y = frozenset(x)
print(y)
#output:
#frozenset({'banana', 'apple', 'cherry'})

"""what is dictionary?
A dictionary is a built-in data type in Python that allows you to store a collection of key-value pairs in a single variable.
Dictionaries are unordered, mutable (changeable), and do not allow duplicate keys.
Dictionaries can store items of different data types, including numbers, strings, and other dictionaries.
Here are some key features of dictionaries in Python:
1) Unordered: The items in a dictionary do not have a defined order, and the order may change.
2) Mutable: You can change, add, or remove items from a dictionary after it has been created.
3) No duplicate keys: Dictionaries do not allow multiple occurrences of the same key.
4) Dynamic size: Dictionaries can grow or shrink in size as items are added or removed.
5) Can contain mixed data types: Dictionaries can store items of different data types.
"""
#creating a dictionary
x = {"name": "apple", "age": 5}
print(x)
#output:
#{'name': 'apple', 'age': 5}
#creating a dictionary from the list
x = ["apple", "banana", "cherry"]
y = dict.fromkeys(x, 0)
print(y)
#output:
#{'apple': 0, 'banana': 0, 'cherry': 0}
#creating a dictionary from the tuple
x = ("apple", "banana", "cherry")
y = dict.fromkeys(x, 0)
print(y)
#output:
#{'apple': 0, 'banana': 0, 'cherry': 0}
#creating a dictionary from the string
x = "apple"
y = dict.fromkeys(x, 0)
print(y)
#output:
#{'a': 0, 'p': 0, 'l': 0, 'e': 0}
#creating a dictionary from the range
x = range(5)
y = dict.fromkeys(x, 0)
print(y)
#output:
#{0: 0, 1: 0, 2: 0, 3: 0, 4: 0}

x={"name": "apple", "age": 5,"name":"apple"}
print(x)
#output:
#{'name': 'apple', 'age': 5}
#creating a dictionary from the frozenset
x = frozenset({"apple", "banana", "cherry"})
y = dict.fromkeys(x, 0)
print(y)
#output:
#{'banana': 0, 'apple': 0, 'cherry': 0}
#length of the dictionary
x = {"name": "apple", "age": 5}
print(len(x)) # it will print the length of the dictionary
#output:
#2
#type of the dictionary
x = {"name": "apple", "age": 5}
print(type(x)) # it will print the type of the dictionary
#output:
#<class 'dict'>

#accessing the dictionary items
x = {"name": "apple", "age": 5}
print(x["name"]) # it will print the value of the key
#output:
#apple
#accessing the dictionary items
x = {"name": "apple", "age": 5}
print(x.get("name")) # it will print the value of the key
#output:
#apple
#accessing the dictionary items
x = {"name": "apple", "age": 5}
print(x.keys()) # it will print the keys of the dictionary
#output:
#dict_keys(['name', 'age'])
#accessing the dictionary items
x = {"name": "apple", "age": 5}
print(x.values()) # it will print the values of the dictionary
#output:
#dict_values(['apple', 5])

#accessing the dictionary items
x = {"name": "apple", "age": 5}
print(x.items()) # it will print the items of the dictionary
#output:
#dict_items([('name', 'apple'), ('age', 5)])

#object of the dictionary
car={
    "name":"ford",
    "model":"mustang",
    "year":1964,
}
print(car)
x=car.keys()
x=car.values()
x=car.items()
print(x)

car["year"]=2020
car.update({"year":2021})
car["color"]="red"
print(car)
#output:
#{'name': 'ford', 'model': 'mustang', 'year': 2020, 'color': 'red'}

# remove from the dictionary
car.pop("year")
print(car)
#output:
# {'name': 'ford', 'model': 'mustang', 'color': 'red'}
car.popitem()
print(car)
#output:
# {'name': 'ford', 'model': 'mustang'}
del car["model"]
print(car)
#output:
# {'name': 'ford'}
car.clear()
print(car)
#output:
# {}
# delete the dictionary


"""
car = {
    "name": "ford",
    "model": "mustang",
    "year": 1964,
}
del car
print(car)
#output:
#Traceback (most recent call last):
"""
#loop of the dictionary
x = {"name": "apple", "age": 5}
for i in x:
    print(i)
#output:
#name
#age
x = {"name": "apple", "age": 5}
for i in x.keys():
    print(i)
#output:
#name
#age
x = {"name": "apple", "age": 5}
for i in x.values():
    print(i)
#output:
#apple
#5
x = {"name": "apple", "age": 5}
for i in x.items():
    print(i)
#output:
#('name', 'apple')
#('age', 5)
x = {"name": "apple", "age": 5}
for i, j in x.items():
    print(i, j)
#output:
#name apple
#age 5

#copy dictionary
x={"name": "apple", "age": 5}
y=x.copy()
print(y)
#output:
# {'name': 'apple', 'age': 5}
"""
x={"name":"apple","age":23}
y=x.duplicate()
print(y)
#output:
#Traceback (most recent call last):
#  File "sample.py", line 1, in <module>
"""
x={"name":"apple","age":23}
y=dict(x)
print(y)
#output:
# {'name': 'apple', 'age': 23}
"""
True or False. Copied dictionaries will not be able to change its item values.

a) True
b) False
options:b) False
explanation:
Copied dictionaries can change their item values because they are separate objects in memory. Modifying one does not affect the other.
code.
x={"name":"apple","age":23}
y=dict(x)
print(y)
#output:
# {'name': 'apple', 'age': 23}


"""

"""nested dictionary
x = {
    "name": "apple",
    "age": 5,
    "address": {
        "city": "newyork",
        "state": "newyork",
    }
}
print(x)
#output:
# {'name': 'apple', 'age': 5, 'address': {'city': 'newyork', 'state': 'newyork'}}
#accessing the nested dictionary
print(x["address"]["city"]) # it will print the value of the key
#output:
#newyork
#accessing the nested dictionary
print(x.get("address").get("city")) # it will print the value of the key
#output:
#newyork
#accessing the nested dictionary

more example,
x = {
    "name": "apple",
    "age": 5,
    "address": {
        "city": "newyork",
        "state": "newyork",
        "country": {
            "name": "usa",
            "code": 1
        }
    }
}
print(x)
#output:
# {'name': 'apple', 'age': 5, 'address': {'city': 'newyork', 'state': 'newyork', 'country': {'name': 'usa', 'code': 1}}}
#accessing the nested dictionary
print(x["address"]["country"]["name"]) # it will print the value of the key
#output:
#usa


"""
"""
what is python if-else statement?
The if-else statement is a control flow statement in Python that allows you to execute different blocks of code based on certain conditions.
It is used to make decisions in your code by checking if a condition is true or false.
The basic syntax of an if-else statement in Python is as follows:
if condition:
    # code to execute if condition is true
else:
    # code to execute if condition is false
"""
#Example of if-else statement
x = 10
y = 5
if x > y:
    print("x is greater than y")
else:
    print("x is less than or equal to y")
#Output:
#x is greater than y
#Example of if-else statement
x = 10
y = 5
if x < y:
    print("x is less than y")
else:
    print("x is greater than or equal to y")
#Output:
#x is greater than or equal to y
#Example of if-else statement
x = 10
y = 5
if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")
#Output:
#x is not equal to y
#Example of if-else statement
x = 10
y = 5
if x != y:
    print("x is not equal to y")
else:

    print("x is equal to y")
#Output:
#x is not equal to y
"""what is elif conditions?
The elif statement is short for "else if" and allows you to check multiple conditions in a single if-else statement.
It is used when you have more than two conditions to check and want to execute different blocks of code based on those conditions.
The basic syntax of an if-elif-else statement in Python is as follows:
if condition1:
    # code to execute if condition1 is true
elif condition2:
    # code to execute if condition2 is true
elif condition3:
    # code to execute if condition3 is true
else:
    # code to execute if all conditions are false
"""
#Example of if-elif-else statement
x = 10
y = 5
if x > y:
    print("x is greater than y")
elif x < y:
    print("x is less than y")
else:
    print("x is equal to y")
#Output:
#x is greater than y
#Example of if-elif-else statement
x = 10
y = 5
if x < y:
    print("x is less than y")
elif x > y:

    print("x is greater than y")
else:
    print("x is equal to y")
#Output:
#x is greater than y

#shorthand if
x = 10
y = 5
print("x is greater than y") if x > y else print("x is less than or equal to y")
#Output:
#x is greater than y

"""what is nested if
A nested if statement is an if statement that is contained within another if statement.
It allows you to check multiple conditions in a hierarchical manner.
The basic syntax of a nested if statement in Python is as follows:
if condition1:
    if condition2:
        # code to execute if condition1 and condition2 are true
    else:
        # code to execute if condition1 is true and condition2 is false
else:
    # code to execute if condition1 is false
"""
#Example of nested if statement
x = 10
y = 5
if x > y:
    if x > 10:
        print("x is greater than 10")
    else:
        print("x is less than or equal to 10")
else:
    print("x is less than or equal to y")
#Output:
#x is less than or equal to 10

#how to use pass and break,continue in if statement
x = 10
if x > 5:
    pass
else:
    print("x is less than or equal to 5")
#Output:
#(no output)
x = 2
if x > 5:
    pass
else:
    print("x is less than or equal to 5")
#Output:
#x is less than or equal to 5

#Example of break statement
for i in range(5):
    if i == 3:
        break
    print(i)

#Output:
#0
#1
#2

#Example of continue statement
for i in range(5):
    if i == 3:
        continue
    print(i)
#Output:
#0
#1
#2
#4

"""definition of pass,continue,break statements
1) pass statement: The pass statement is nothing but the placholder used to prevent syntax errors when a block of code is required but don't want to write any logic yet.
2) continue statement: The continue statement is used to skip the current iteration of a loop and move to the next iteration. It is often used when you want to skip certain conditions in a loop.
3) break statement: The break statement is used to exit a loop prematurely. It is often used when you want to stop the loop based on a certain condition.
"""

"""what is python match?
The match statement is a new feature introduced in Python 3.10 that allows you to perform pattern matching on data structures.
It is similar to switch-case statements found in other programming languages.
The basic syntax of a match statement in Python is as follows:
match variable:
    case pattern1:
        # code to execute if variable matches pattern1
    case pattern2:
        # code to execute if variable matches pattern2
    case _:
        # code to execute if variable does not match any patterns
"""
#Example of match statement
x = 10
match x:
    case 1:
        print("x is 1")
    case 2:
        print("x is 2")
    case 10:
        print("x is 10")
    case _:
        print("x is something else")
#Output:
#x is 10
#Example of match statement
x = 10
match x:
    case 1:
        print("x is 1")
    case 2:
        print("x is 2")
    case 3:
        print("x is 3")
    case _:
        print("x is something else")
#output:
#x is something else

x=10
match x:
    case 1 | 2 | 3 |10:
        print("x is 1, 2, 3 or 10")
    case _:
        print("x is something else")
#output:
#x is 1, 2, 3 or 10
#Example of match statement
x = 10
match x:
    case 1 | 2 | 3:
        print("x is 1, 2 or 3")
    case 10:
        print("x is 10")
    case _:
        print("x is something else")
#output:
#x is 10
"""if statement guards using match statement
A guard is a condition that is used to filter the cases in a match statement.
It allows you to specify additional conditions for a case to be executed.
The basic syntax of a match statement with guards in Python is as follows:
match variable:
    case pattern if condition:
        # code to execute if variable matches pattern and condition is true
    case pattern:
        # code to execute if variable matches pattern
    case _:
        # code to execute if variable does not match any patterns
"""
#Example of match statement with guards
x = 10
match x:
    case 10 if x > 5:
        print("x is 1 and greater than 5")
    case 2 if x < 5:
        print("x is 2 and less than 5")
    case _:
        print("x is something else")
#Output:
#x is 1 and greater than 5

"""what is while statement?
The while statement is a control flow statement in Python that allows you to execute a block of code repeatedly as long as a certain condition is true.
It is used to create loops that continue until a specific condition is met.
The basic syntax of a while statement in Python is as follows:
while condition:
    # code to execute while condition is true
"""
#Example of while statement
x = 0
while x < 5:
    print(x)
    x += 1
#Output:
#0
#1
#2
#3
#4

#break statement
x=0
while x<5:
    if x==3:
        break
    print(x)
    x=x+1

#Output:
#0
#1
#2
#continue statement
x=0
while x<5:
    if x==2:
        x=x+1
        continue
    print(x)
    x=x+1
#Output:
#0
#1
#3
#4

"""what is for statment>
The for statement is a control flow statement in Python that allows you to iterate over a sequence (such as a list, tuple, or string) or other iterable objects.
It is used to execute a block of code for each item in the sequence.
The basic syntax of a for statement in Python is as follows:
for item in sequence:
    # code to execute for each item in the sequence
"""
#Example of for statement
x = ["apple", "banana", "cherry"]
for i in x:
    print(i)
#Output:
#apple
#banana
#cherry
#Example of for statement
x = ("apple", "banana", "cherry")
for i in x:
    print(i)
#Output:
#apple
#banana
#cherry
#Example of for statement
x = "apple"
for i in x:
    print(i)
#Output:
#apple
#Example of for statement
x = range(5)
for i in x:
    print(i)
#Output:
#0
#1
#2
#3
#4
#Example of for statement
x = {"apple", "banana", "cherry"}
for i in x:
    print(i)
#Output:
#banana
#apple
#cherry
#Example of for statement
x = {"name": "apple", "age": 5}
for i in x:
    print(i)
#Output:
#name
#age
#Example of for statement
x = {"name": "apple", "age": 5}
for i in x.keys():
    print(i)
#Output:
#name
#age

fruits=["apple","banana","cherry"]
veg=["carrot","potato","onion"]
for i in fruits:
    for j in veg:
        print(i,j)
#Output:
#apple carrot
#apple potato
#apple onion
#banana carrot
#banana potato
#banana onion
#cherry carrot
#cherry potato
#cherry onion

"""what is function?
A function is a block of reusable code that performs a specific task.
Functions are used to organize code into smaller, manageable pieces that can be called multiple times throughout a program.
Functions can take input parameters and return output values.
The basic syntax of a function in Python is as follows:
def function_name(parameters):
    # code to execute
    return value
"""
#Example of function
def greet(name):
    print("Hello, " + name + "!")
greet("Alice")
#Output:
#Hello, Alice!
def fun():
    if x%2==0:
        return "even"
    else:
        return "odd"

x=int(input())
print("given numbers are:"+fun())

"""what is arguments
Arguments are the values that are passed to a function when it is called.
They are used to provide input to the function so that it can perform its task.
There are two types of arguments in Python:
1) Positional arguments: These are the most common type of arguments. They are passed to the function in the order they are defined in the function's parameter list.
2) Keyword arguments: These are arguments that are passed to the function using the parameter name. They allow you to specify which argument corresponds to which parameter, regardless of the order in which they are defined.
"""
#Example of positional arguments
def add(x, y):
    return x + y
result = add(5, 10)
print(result)
#Output:
#15
#Example of keyword arguments
def add(x, y):
    return x + y
result = add(y=10, x=5)
print(result)
#Output:
#15

#Example of default arguments
def add(x, y=10):
    return x + y
result = add(5)
print(result)

#Output:
#15

#factorial of a number

def my_fun(n):
    while(n!=0):
        return n*my_fun(n-1)
    return 1
x=int(input("enter the number"))
result=my_fun(x)
print(result)

"""can u explain this code step by step with examples
def my_fun(n):
    while(n!=0):
        return n*my_fun(n-1)
    return 1

This code defines a recursive function called `my_fun` that calculates the factorial of a given number `n`. Let's break it down step by step:
1. **Function Definition**: The function `my_fun` is defined with one parameter `n`. This parameter represents the number for which we want to calculate the factorial.
2. **Base Case**: The function checks if `n` is not equal to 0 (`while(n!=0)`). If `n` is 0, the function will return 1, which is the base case for factorial (0! = 1).
3. **Recursive Case**: If `n` is not 0, the function will return `n` multiplied by the result of calling `my_fun` with `n-1`. This is the recursive case, where the function calls itself with a smaller value of `n`.


"""

"""1) If you do not know the number of arguments that will be passed into your function, there is a prefix you can add in the function definition, which prefix?


 def my_function( kids):
  print("The youngest child is " + kids[2])

answer is *
2)If you do not know the number of keyword arguments that will be passed into your function, there is a prefix you can add in the function definition, which prefix?


def my_function(  kid):
  print("His last name is " + kid["lname"])

answer is **
"""

"""why we use lambda function
Lambda functions are anonymous functions that can have any number of arguments but only one expression. They are often used for short, throwaway functions that are not needed elsewhere in the code.
Lambda functions are defined using the `lambda` keyword, followed by the arguments, a colon, and the expression.
The basic syntax of a lambda function in Python is as follows:
lambda arguments: expression
"""
#Example of lambda function
x = lambda a, b: a + b
print(x(5, 10))
#Output:
#15
#Example of lambda function
x = lambda a, b: a * b
print(x(5, 10))
#Output:
#50
#Example of lambda function
x = lambda a, b: a - b
print(x(5, 10))
#Output:
#-5

x=lambda a,b,c:a+b+c
print(x(2,3,4))
#Output:
#9

"""what is class and objects
A class is a blueprint for creating objects. It defines the properties and methods that the objects created from the class will have.
An object is an instance of a class. It represents a specific realization of the class with its own unique data.
Classes are used to encapsulate data and behavior in a single entity, allowing for better organization and modularity in code.
The basic syntax of a class in Python is as follows:
class ClassName:
    # class attributes
    # class methods
"""
#Example of class and object
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("Woof!")
    def get_info(self):
        return f"{self.name} is {self.age} years old."
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)
print(dog1.get_info())
#Output:
#Buddy is 3 years old.
"""explain code line by line
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("Woof!")
    def get_info(self):
        return f"{self.name} is {self.age} years old."


"""
class fruits:
    def __init__(self,name,quantity):
        self.name=name
        self.quantity=quantity

    def get_info(self):
        return f"{self.name} is {self.quantity}kg"

fruits1=fruits("apple",5)
fruits2=fruits("banana",10)
print(fruits1.get_info())
print(fruits2.get_info())

"""__ _init_ _ method
The `__init__` method is a special method in Python classes that is automatically called when an object of the class is created. It is used to initialize the object's attributes with the values passed as arguments.
The `__init__` method takes `self` as the first parameter, which refers to the instance of the class being created. The other parameters are used to set the initial values of the object's attributes.
The `__init__` method is also known as the constructor method.
"""

"""__str__ method
The `__str__` method is a special method in Python classes that is used to define a string representation of the object. It is automatically called when the `print()` function is used on an object of the class.
The `__str__` method takes `self` as the first parameter, which refers to the instance of the class. It should return a string that represents the object in a human-readable format.
The `__str__` method is often used to provide a more meaningful representation of the object when it is printed.
"""
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print("Woof!")
    def get_info(self):
        return f"{self.name} is {self.age} years old."
    def __str__(self):
        return f"Dog(name={self.name}, age={self.age})"
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)
print(dog1)
#Output:
#Dog(name=Buddy, age=3)

"""1)When the class object is represented as a string, there is a function that controls what should be returned, which one?


a) __init__()
b) __str__()
c) __return__()
options:b) __str__()

"""
"""what is inheritance?
A inheritance is nothing but the process of acquiring the properties and behaviors of another class.
It allows you to create a new class that is based on an existing class, inheriting its attributes and methods.
This promotes code reusability and allows you to create a hierarchy of classes.
The basic syntax of inheritance in Python is as follows:
class ParentClass:
    # class attributes and methods
class ChildClass(ParentClass):
    # class attributes and methods
"""
#Example of inheritance
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Animal speaks")
class Dog(Animal):
    def bark(self):
        print("Woof!")
dog = Dog("Buddy")
dog.speak()
dog.bark()

#Output:
#Animal speaks
#Woof!
#Example of inheritance
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Animal speaks")
class Dog(Animal):
    def bark(self):
        print("Woof!")
class Cat(Animal):
    def meow(self):
        print("Meow!")
dog = Dog("Buddy")
cat = Cat("Kitty")
dog.speak()
cat.speak()
dog.bark()
cat.meow()
#Output:
#Animal speaks
#Animal speaks
#Woof!
#Meow!
"""what is multiple inheritance?
Multiple inheritance is a feature in Python that allows a class to inherit attributes and methods from more than one parent class.
This allows you to create a new class that combines the properties and behaviors of multiple classes.
The basic syntax of multiple inheritance in Python is as follows:
class ParentClass1:
    # class attributes and methods
class ParentClass2:
    # class attributes and methods
class ChildClass(ParentClass1, ParentClass2):
    # class attributes and methods
"""
#Example of multiple inheritance
class Parent1:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Parent1 speaks")
class Parent2:
    def __init__(self, age):
        self.age = age

    def talk(self):
        print("Parent2 talks")
class Child(Parent1, Parent2):
    def __init__(self, name, age):
        Parent1.__init__(self, name)
        Parent2.__init__(self, age)

    def info(self):
        print(f"{self.name} is {self.age} years old.")
child = Child("Buddy", 5)
child.speak()
child.talk()
child.info()
#Output:
#Parent1 speaks
#parent2 talks
#Buddy is 5 years old.

"""what is python iterators
An iterator is an object that allows you to iterate over a collection (such as a list, tuple, or dictionary) one element at a time.
Iterators implement two special methods: `__iter__()` and `__next__()`.
for example:
1) __iter__(): This method is called when the iterator is created. It returns the iterator object itself.
2) __next__(): This method is called to get the next value from the iterator. It raises a `StopIteration` exception when there are no more values to return.
"""
#Example of iterator
class MyIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            value = self.data[self.index]
            self.index += 1
            return value
        else:
            raise StopIteration
my_list = [1, 2, 3, 4, 5]
my_iterator = MyIterator(my_list)
for item in my_iterator:
    print(item)
#Output:
#1
#2
#3
#4
#5

"""what is polymorphism
Polymorphism is a programming concept that allows objects of different classes to be treated as objects of a common superclass.
It allows you to define a single interface for different data types.
In Python, polymorphism is achieved through method overriding and duck typing.
Method overriding allows a subclass to provide a specific implementation of a method that is already defined in its superclass.
Duck typing allows you to use an object based on its behavior rather than its type.
"""
#Example of polymorphism
class Animal:
    def speak(self):
        print("Animal speaks")
class Dog(Animal):
    def speak(self):
        print("Dog barks")
class Cat(Animal):
    def speak(self):
        print("Cat meows")
def animal_sound(animal):
    animal.speak()
dog = Dog()
cat = Cat()
animal_sound(dog)
animal_sound(cat)
#Output:
#Dog barks
#Cat meows

"""python scope
Scope refers to the visibility and accessibility of variables in a program. In Python, there are four types of scopes:
1) Local scope: Variables defined inside a function have a local scope. They are only accessible within that function.
2) Enclosing scope: Variables defined in the enclosing function (if any) are accessible to nested functions.
3) Global scope: Variables defined outside of any function have a global scope. They are accessible throughout the entire program.
4) Built-in scope: Variables defined in the built-in namespace are accessible throughout the program.
"""
#Example of local scope
def my_function():
    x = 10
    print(x)
my_function()
#Output:
#10

#Example of global scope
x = 10
def my_function():
    print(x)
my_function()
#Output:
#10

#Example of enclosing scope

def outer_function():
    x = 10
    def inner_function():
        print(x)
    inner_function()
outer_function()
#Output:
#10

#Example of built-in scope
print(len("Hello"))
#Output:
#5

"""what is module
A module is a file containing Python code that can define functions, classes, and variables. It allows you to organize your code into separate files for better modularity and reusability.
Modules can be imported into other Python programs using the `import` statement.
There are two types of modules in Python:
1) Built-in modules: These are modules that come with Python and provide various functionalities. Examples include `math`, `os`, and `sys`.
2) User-defined modules: These are modules created by the user to organize their code. You can create a module by simply saving a Python file with a `.py` extension.
"""
#Example of built-in module
import math
print(math.sqrt(16))

#Output:
#4.0

#Example of user-defined module
# Create a file named `my_module.py` with the following content:
#def greet(name):
    #print("Hello, " + name + "!")
# In another file, you can import and use the module:
import my_module
my_module.greet("Alice")
#Output:
#Hello, Alice!

#Example of user-defined module
# Create a file named `my_module.py` with the following content:
#def add(x, y):
    #return x + y
# In another file, you can import and use the module:
import my_module
result = my_module.add(5, 10)
print(result)
#Output:
#15

"""python dates
Python provides a built-in module called `datetime` that allows you to work with dates and times. It provides classes for manipulating dates and times in both simple and complex ways.
The `datetime` module has several classes, including:
1) `datetime`: Represents a combination of date and time.
2) `date`: Represents a date (year, month, and day).
3) `time`: Represents a time (hour, minute, second, and microsecond).
4) `timedelta`: Represents the difference between two dates or times.
5) `timezone`: Represents a timezone.
"""

#Example of datetime
from datetime import datetime
now = datetime.now()
print("Current date and time:", now)
#Output:
#Current date and time: 2023-10-01 12:34:56.789012
#Example of date
from datetime import date

today = date.today()
print("Today's date:", today)
#Output:
#Today's date: 2023-10-01
#Example of time
from datetime import time
current_time = time(12, 34, 56)
print("Current time:", current_time)
#Output:
#Current time: 12:34:56
#Example of timedelta
from datetime import timedelta
from datetime import datetime
now = datetime.now()
delta = timedelta(days=5)
future_date = now + delta
print("Future date:", future_date)
#Output:
#Future date: 2023-10-06 12:34:56.789012

"""python math
The `math` module in Python provides various mathematical functions and constants. It allows you to perform mathematical operations such as trigonometry, logarithms, and more.
The `math` module includes functions like:
1) `math.sqrt(x)`: Returns the square root of `x`.
2) `math.pow(x, y)`: Returns `x` raised to the power of `y`.
3) `math.sin(x)`: Returns the sine of `x` (in radians).
4) `math.cos(x)`: Returns the cosine of `x` (in radians).
5) `math.tan(x)`: Returns the tangent of `x` (in radians).
6) `math.log(x)`: Returns the natural logarithm of `x`.
7) `math.factorial(x)`: Returns the factorial of `x`.
8) `math.pi`: Represents the value of pi (3.14159...).
9) `math.e`: Represents the value of Euler's number (2.71828...).
"""

#Example of math module
import math
print("Square root of 16:", math.sqrt(16))
#Output:
#Square root of 16: 4.0

#Example of math module
import math
print("Value of pi:", math.pi)
#Output:
#Value of pi: 3.141592653589793

#Example of math module
import math
print("Value of e:", math.e)
#Output:
#Value of e: 2.718281828459045

#Example of math module
import math
print("Factorial of 5:", math.factorial(5))
#Output:
#Factorial of 5: 120

#Example of math module
import math
print("Logarithm of 10:", math.log(10))
#Output:
#Logarithm of 10: 2.302585092994046

#Example of math module
import math
print("Sine of 30 degrees:", math.sin(math.radians(30)))
#Output:
#Sine of 30 degrees: 0.49999999999999994

#Example of math module
import math
print("Cosine of 60 degrees:", math.cos(math.radians(60)))
#Output:
#Cosine of 60 degrees: 0.5000000000000001

"""python json
The `json` module in Python provides functions for working with JSON (JavaScript Object Notation) data. JSON is a lightweight data interchange format that is easy to read and write for humans and machines.
It is commonly used for data exchange between a server and a web application.
The `json` module includes functions like:
1) `json.dumps()`: Converts a Python object into a JSON string.
2) `json.loads()`: Converts a JSON string into a Python object.
3) `json.dump()`: Writes a Python object to a JSON file.
4) `json.load()`: Reads a JSON file and converts it into a Python object.
"""
#Example of json module
import json
# Convert a Python object into a JSON string
data = {"name": "Alice", "age": 25}
json_string = json.dumps(data)
print("JSON string:", json_string)
#Output:
#JSON string: {"name": "Alice", "age": 25}

#Example of json module
import json
# Convert a JSON string into a Python object
json_string = '{"name": "Alice", "age": 25}'
data = json.loads(json_string)
print("Python object:", data)
#Output:
#Python object: {'name': 'Alice', 'age': 25}

"""what is regex
Regular expressions (regex or regexp) are a powerful tool for matching patterns in strings. They allow you to search, match, and manipulate text based on specific patterns.
Regular expressions are used in various programming languages, including Python, to perform tasks such as:
1) Searching for specific patterns in text.
2) Replacing text based on patterns.
3) Validating input formats (e.g., email addresses, phone numbers).
4) Splitting strings based on patterns.
5) Extracting specific parts of strings.
"""

"""what try exception catch finally else
The `try`, `except`, `finally`, and `else` blocks are used in Python for exception handling. They allow you to handle errors gracefully and ensure that your program continues to run even when an error occurs.
1) `try`: The code that may raise an exception is placed inside the `try` block. If an exception occurs, the control is transferred to the `except` block.
2) `except`: The code that handles the exception is placed inside the `except` block. You can specify the type of exception you want to catch.
3) `finally`: The code inside the `finally` block is always executed, regardless of whether an exception occurred or not. It is often used for cleanup actions, such as closing files or releasing resources.
4) `else`: The code inside the `else` block is executed if no exceptions occur in the `try` block. It is optional and can be used to specify code that should run only when no exceptions are raised.
"""
#Example of try-except-finally
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Division by zero error!")
finally:
    print("This block always executes.")
#Output:
#Division by zero error!
#This block always executes.

#Example of try-except-else
try:
    x = 10 / 2
    print("Result:", x)
except ZeroDivisionError:
    print("Division by zero error!")
else:
    print("No exceptions occurred.")
#Output:
#Result: 5.0

"""what is file handling
File handling in Python refers to the process of reading from and writing to files. Python provides built-in functions and methods for file handling, allowing you to work with files easily.
There are several modes for opening files:
1) `r`: Read mode (default). Opens a file for reading.
2) `w`: Write mode. Opens a file for writing (creates a new file or truncates an existing file).
3) `a`: Append mode. Opens a file for appending (creates a new file if it does not exist).
4) `b`: Binary mode. Opens a file in binary mode (used for non-text files).
5) `t`: Text mode (default). Opens a file in text mode.
6) `x`: Exclusive creation mode. Creates a new file, fails if the file already exists.
"""

#Example of file handling
# Open a file for writing
with open("example.txt", "w") as file:
    file.write("Hello, World!")
#Output:
# (no output, but a file named "example.txt" is created with the content "Hello, World!")
#Example of file handling
# Open a file for reading
with open("example.txt", "r") as file:
    content = file.read()
    print("File content:", content)
#Output:
#File content: Hello, World!

#Example of file handling
# Open a file for appending
with open("example.txt", "a") as file:
    file.write("\nThis is a new line.")
#Output:
# (no output, but the file "example.txt" is updated with a new line)
#Example of file handling
# Open a file for reading
with open("example.txt", "r") as file:
    content = file.read()
    print("Updated file content:", content)

#Output:
#Updated file content: Hello, World!
#This is a new line.
#Example of file handling

# Open a file for writing in binary mode
with open("example.bin", "wb") as file:
    file.write(b"Hello, Binary World!")
#Output:
# (no output, but a file named "example.bin" is created with the content "Hello, Binary World!")







































