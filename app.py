what is python
a python is a high level programming language used for web development,software development,data science,artificial intelligence and more.
it is easy to learn and read.
it is interpreted language.
it is dynamically typed language.
it is open source language.
it is object oriented programming language.
it is portable language.
it is cross platform language.

what is flask
A flask is a micro web framework written in python.it is used to build web applications.it is lightweight and easy to use.it is open source.it is easy to learn and read.it is flexible.it is scalable.it is secure.it is portable.
    return jsonify({"name":"sridhar","age":24})
if __app__=='__main__':
    app.run(debug=True)

7) what is the difference between flask and django?
flask is a micro web framework written in python.django is a high level web framework written in python.
django is a full stack web framework written in python.
from flask import Flask, jsonify
app=Flask(__name__)
@app.route('/')
def hello():
    return jsonify({"name":"sridhar","age":24})

if __name__=='__main__':
    app.run(debug=True)

8)what is variable rules in flask?
A variable rules is nothing but the variable part of the url.it is used to pass the variable part of the url to the function.
from flask import Flask
app=Flask(__name__)
@app.route('/user/<username>')
def show_user_profile(username):
    return 'User %s' % username
if __name__=='__main__':
    app.run(debug=True)

9) how do u handle 404 error in flask?
A 404 error is nothing but the page not found error.it is used to handle the error when the user goes to a wrong url.
from flask import Flask, render_template
app=Flask(__name__)
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404
if __name__=='__main__':
    app.run(debug=True)

10 how do u handle 400,500,error?
A 400 error is nothing but the bad request error.it is used to handle the error when the user sends a bad request.
A 500 error is nothing but the internal server error.it is used to handle the error when the server has an error.

11)what is function?
A function is a block of code that performs a specific task.it is used to organize the code.it is used to reuse the code.it is used to make the code more readable.it is used to make the code more maintainable.
def function_name(parameters):
    """docstring"""
    statement(s)
    return expression
function_name(arguments)
function_name(arguments)
function_name()
function_name(arguments)

12) what is the difference between function and method?
A function is a block of code that performs a specific task.it is used to organize the code.it is used to reuse the code.it is used to make the code more readable.it is used to make the code more maintainable.
A method is a function that is associated with an object.it is used to perform a specific task on the object.it is used to access the object's attributes.it is used to modify the object's attributes.it is used to make the code more readable.it is used to make the code more maintainable.

13) what is lambda function?
A lambda function is a small anonymous function.it is used to create small functions.it is used to create functions that are not bound to a name.it is used to create functions that are not bound to a name.it is used to create functions that are not bound to a name.it is used to create functions that are not bound to a name.
lambda arguments: expression
add=lambda x,y:x+y

print(add(2,3))

14) what is map function?
A map function is a built-in function that is used to apply a function to all the items in an iterable.it is used to create a new iterable.it is used to make the code more readable.it is used to make the code more maintainable.
map(function, iterable)
def square(x):
    return x*x
numbers=[1,2,3,4,5]
squared_numbers=list(map(square,numbers))
print(squared_numbers)
#output:[1,4,9,16,25]

15)WHAT IS PARAMETER AND ARGUMENT?
A parameter is a variable that is used to pass data to a function.it is used to define the function.it is used to make the code more readable.it is used to make the code more maintainable.

An argument is a value that is passed to a function.it is used to call the function.it is used to make the code more readable.it is used to make the code more maintainable.
def add(x,y): #x and y are parameters

    return x+y
print(add(2,3)) #2 and 3 are arguments

16) what is recursion?
A recursion is a function that calls itself.it is used to solve problems that can be broken down into smaller sub-problems.it is used to make the code more readable.it is used to make the code more maintainable.
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))
#output:120
17) what is the difference between recursion and iteration?
A recursion is a function that calls itself.it is used to solve problems that can be broken down into smaller sub-problems.it is used to make the code more readable.it is used to make the code more maintainable.
An iteration is a process of repeating a block of code.it is used to solve problems that can be solved by repeating a block of code.it is used to make the code more readable.it is used to make the code more maintainable.
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))
#output:120

18)what is try,except,finally?
A try,except,finally is a block of code that is used to handle exceptions.it is used to make the code more readable.it is used to make the code more maintainable.
try:
    #code that may raise an exception
    x=1/0
except ZeroDivisionError:
    #code that runs if an exception occurs
    print("division by zero")
finally:
    #code that always runs
    print("this block always runs")

19)what is operator overloading?
A operator overloading is a feature that allows you to define the behavior of operators for user-defined types.it is used to make the code more readable.it is used to make the code more maintainable.
class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,other):
        return Point(self.x+other.x,self.y+other.y)
    def __str__(self):

20)What is operator overriding

A operator overriding is a feature that allows you to define the behavior of operators for user-defined types.it is used to make the code more readable.it is used to make the code more maintainable.

21)what is generative ai?
A generative ai is a type of artificial intelligence that is used to create new content.it is used to create images,videos,text and more.it is used to make the code more readable.it is used to make the code more maintainable.

23)what is ai and ml?
A ai is a branch of computer science that is used to create intelligent machines.it is used to make the code more readable.it is used to make the code more maintainable.
what is stack and queue?
A stack is a data structure that follows the last in first out(LIFO) principle.it is used to store data.it is used to make the code more readable.it is used to make the code more maintainable.
A queue is a data structure that follows the first in first out(FIFO) principle.it is used to store data.it is used to make the code more readable.it is used to make the code more maintainable.

25)
what is linked list?
A linked list is a data structure that consists of a sequence of nodes.it is used to store data.it is used to make the code more readable.it is used to make the code more maintainable.
from flask import Flask, jsonify, render_template, request
