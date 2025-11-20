import requests

URL = "https://api.pokemonbattle.ru/v2/"
TOKEN = 'you token here'
HEADER = {'Content-Type': 'application/json'}


response = requests.get(url= URL +'pokemons', headers= HEADER)
print(response.json()['data'][0]['name'])
print(response.status_code) 
'''print(response.text)'''

