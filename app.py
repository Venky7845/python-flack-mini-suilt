from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "Welcome to Route"

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "Welcome to Route"

if __name__ == '__main__':
    app.run(debug=True, port=5001)
