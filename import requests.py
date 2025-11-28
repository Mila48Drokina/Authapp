import requests

# Попробовать найти документацию API
response = requests.get('https://psytests.org/api/docs')
# Или проверить robots.txt
response = requests.get('https://psytests.org/robots.txt')