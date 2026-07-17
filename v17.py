import json

with open("kontakt.json" , 'r') as f:
    data  =  json.load(f)
    print(data)