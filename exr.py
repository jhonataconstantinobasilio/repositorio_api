import requests

r= requests.get('http://pokeapi.co/api/v2/pokemon/pikachu')

j = r.json()

print(j.get('abilities'))