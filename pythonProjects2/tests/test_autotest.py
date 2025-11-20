import requests
import pytest
URL = "https://api.pokemonbattle.ru/v2/"
TOKEN = 'you token here'
HEADER = {'Content-Type': 'application/json'}
NAME = 'Олег'


def test_status_code():
    response = requests.get(url = URL+"pokemons")
    assert response.status_code == 200 

def test_response_part():
    response_part = requests.get(url = URL+"pokemons", params={'trainer_id': '42563'})
    assert response_part.json()['data'][0]['name'] == "skuntank"

@pytest.mark.parametrize('key, value', [('name','skuntank'),('trainer_id', '42563'),('id', '523983')])
def test_parametrize(key, value):
    response_paramertize = requests.get(url = URL+"pokemons", params={'trainer_id': '42563'})
    assert response_paramertize.json()['data'][0][key] == value