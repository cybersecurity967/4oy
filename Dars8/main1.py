import requests

response = requests.get('https://api.restcountries.com/countries/v5?q=canada',
headers={'Authorization': 'Bearer rc_live_195ce3bd0028464ba8a97ab861c09b75'})

data = response.json()
countries = data['data']['objects']

for info in countries:
    print(info['names']['common'])
