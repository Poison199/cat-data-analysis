import requests

def fetch_cat_data():
    url = 'https://api.thecatapi.com/v1/breeds'
    response = requests.get(url)
    return response.json()
