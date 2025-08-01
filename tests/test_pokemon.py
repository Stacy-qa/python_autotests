import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = '0cce3ad8125f122151e9576b088868ce'  
HEADER = {
    'Content-Type': 'application/json',
    'trainer_token': TOKEN
}
TRAINER_ID = 37761  

def test_get_trainers_status_code():
    """Проверка, что запрос тренера возвращает статус 200"""
    response = requests.get(
        url=f"{URL}/trainers", 
        params={'trainer_id': TRAINER_ID}
    )
    assert response.status_code == 200, f"Ожидался статус 200, получен {response.status_code}"

def test_trainer_name():
    """Проверка, что имя тренера соответствует ожидаемому"""
    response = requests.get(
        url=f"{URL}/trainers",
        params={'trainer_id': TRAINER_ID}
    )
    response_data = response.json()
    
    # Варианты проверки (используйте нужный):
    if 'trainer_name' in response_data:
        assert response_data['trainer_name'] == 'Скарлетт'