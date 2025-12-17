"""
1) what is flask?
A flask is lightweight web framework in python is used to built web appilication and api.it's called a micro framework because it doesn't built in tools like form validation and database layers but its scalable and extendable using plugins.

2) how do u install Flask?
pip install Flask

3)how do u create simple Flask app

from flask import flask//import flask module

app=Flask(__name__)// create flask web application instance

@app.route('/')     //this is define as route url endpoint in that case ('/') this as route end point.in decorator tells to flask for run the hello function
def hello():        //function named as hello
    return "hello world"  //return in plan text format 


if __name__=='__main__':// this is define as main function if u run python app.py it run automatically at the same if this module used other python script it won't run
    app.run(debug=True)// it start for flask web application

true means debug mode as on that means detailed error message shown in browser
false means debug mode as off that means no live detailled error message in browser
ip address means it access for other device on other network
port:5000 means it means default mentioned port


4) what is route in flask?
A route is a url path mapped to a python function.it use decorator tell flask for run the python function.
@app.route('/')

5)what are the different HTTP methods supported by flask
Get-->fetch/reterive the data
post-->send data to server
put -->update full resources
patch -->update only part of the resource
delete--> delete a resource

5) what is render_template?
A render_template is nothing but the that loads and returns the html file from the template folder
in normal return function not used for full web application that's why we used render_template.
from flask import flask,render_template
app=Flask('__main__')
@app.route("/")
def hello():
    return 
    render_template(""hello.html,name="sridhar")
if __app__=='__main__':
    app.run(debug=True)

6) flask template?
A flask template create a html files using jinja2 inside the temp folder.
<h1> welcome {name}</h1>
once flask template created render templates loads and return the html file.

jinja 2 is an template engine used by flask is just variable used in {} inside html tag.

7)how do u return json data in jsonify?
from flask import flask,render_template
app=Flask('__main__')
@app.route("/")
def hello():
    return jsonify({"message":"hello world})
if __app__=='__main__':
    app.run(debug=True)

8) what is request and response?
A request is used to hold/receive data from the frontend
A response is used to sent data to the frontend for the processing

9)how do u handled 404 and 500 error
in Flask , i handled errors like 404 and 500 using @app.errorhandler.for example if user goes wrong url that time it uses 404 error not found the url page.
and then in ui has error and bugs in code in shows error in 500 error templates

10) what is abort() and raise

A abort is nothing but the intentionally stop the request and send an error stauts(abort(403))
raise is used for python exceptions

11)how do u log errors in flask
we have to import built-in logging module.it shows detailled error message in terminal

12)how do u handled from validation errors or user input?
use request.form or lib like WTforms or marshmallow this will shows 400 bad request when u missed the input


"""

