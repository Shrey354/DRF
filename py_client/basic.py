import requests

#endpoint = "https://httpbin.org/200"
#endpoint = "https://httpbin.org/anything"
endpoint = "http://127.0.0.1:8000/api"

get_response = requests.get(endpoint, json={'text' : 'hello world'})

print(get_response.json()['message'])
print(get_response.text)