from flask import Flask, request, jsonify

app = Flask(__name__)

# Simple rule-based responses
responses = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! How are you today?",
    "bye": "Goodbye! Have a nice day!",
    "how are you": "I'm just a bot, but I'm doing great! 😊",
    "default": "Sorry, I didn’t understand that. Can you rephrase?"
}

@app.route('/chat',methods=['post'])
def chat():
    user_message=request.args.get("msg","").lower()
    responses=responses.get(user_message,responses["default"])
    return jso