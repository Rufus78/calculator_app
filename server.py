from flask import Flask, jsonify, request
from function import add, sub, mul, div


app = Flask(__name__)

@app.route('/operations', methods=['POST'])
def calculator():
    data = request.form
    number1 = float(data['number1'])
    number2 = float(data['number2'])
    process = data['process']
    if process == 'add':
        return add(number1, number2)
    elif process == 'sub':
        return sub(number1, number2)
    elif process == 'mul':
        return mul(number1, number2)
    elif process == 'div':
        return div(number1, number2)
    else:
        return ("give the correct process name like add, sub, mul, div")

app.run(debug=True)