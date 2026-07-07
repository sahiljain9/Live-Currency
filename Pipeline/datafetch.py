import requests

def fetch_data():
    url = "https://api.exchangerate.fun/latest?base=USD"

    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print("Error:", response.status_code)
        return None