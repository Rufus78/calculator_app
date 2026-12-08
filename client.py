import requests

data_to_send = {
    "number1": '4',
    "number2": '5',
    "process": 'add'
}
url = 'http://localhost:5000/operations'
response = requests.post(url = url, data = data_to_send)

if response.status_code == 200:
    print(response.text)
else:
    print(f'Exixting with errorcode {response.status_code}')