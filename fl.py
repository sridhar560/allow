from flask import Flask, jsonify

app = Flask(__name__)

root_toggle = True
status_toggle = True

@app.route("/")
def end():
    global root_toggle
    if root_toggle:
        root_toggle = False
        return jsonify(message="hi")
    else:
        root_toggle = True
        return jsonify(message="bye")

@app.route("/status")
def status():
    global status_toggle
    if status_toggle:
        status_toggle = False
        return jsonify(status="not ok")
    else:
        status_toggle = True
        return jsonify(status="ok")

if __name__ == '__main__':
    app.run(debug=True)
