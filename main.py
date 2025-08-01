import requests
import json


URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = '0cce3ad8125f122151e9576b088868ce' 
HEADER = {
    'Content-Type': 'application/json',
    'trainer_token': TOKEN
}

# 1. Создаем покемона 
body_create = {
    "name": "Бульбазавр",
    "photo_id": "1"  
}

response_create = requests.post(
    url=f"{URL}/pokemons", 
    headers=HEADER, 
    json=body_create
)
print("Создание покемона:", response_create.text)

# 2. Меняем имя покемона
if response_create.status_code == 201:
    pokemon_id = response_create.json()['id']
    
    body_rename = {
        "pokemon_id": pokemon_id,
        "name": "Чармандер",
        "photo_id": "7"  
    }
    
    response_rename = requests.put(
        url=f"{URL}/pokemons", 
        headers=HEADER, 
        json=body_rename
    )
    print("Переименование:", response_rename.text)
    
    # 3. Ловим покемона
    response_catch = requests.post(
        url=f"{URL}/trainers/add_pokeball", 
        headers=HEADER,
        json={"pokemon_id": pokemon_id}
    )
    print("Ловля покемона:", response_catch.text)
else:
    print("Ошибка:", response_create.json()['message'])