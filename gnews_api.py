from urllib.parse import urlencode
from decouple import config
import requests

API_KEY=config("API_KEY")
ENDPOINT = config("ENDPOINT")


def get_articles() -> any:
    parameters = {
        "category": "technology",
        "lang": "en",
        "country": "us",
        "max": 5,
        "apikey": API_KEY
    }

    query_string = urlencode(parameters)

    url = f"https://gnews.io/api/v4/{ENDPOINT}?{query_string}"

    # Make the request
    response = requests.get(url)

    #C heck if the request was sucessfule
    if response.status_code == 200:
        data = response.json()        
    else:
        data = []
        print(f"Error: {response.status_code}")
        print(response.text)

    return data


def list_articles(data: any) -> None:
    """Returns the list of articles fetched

    Args:
        articles (any): Articles fetched
    """

    if data != []: 
        for article in data["articles"]:
            print(article["title"])
            print(article["description"])
            print(article["url"])
            print()

if __name__ == '__main__':
    data = get_articles()
    list_articles(data)
