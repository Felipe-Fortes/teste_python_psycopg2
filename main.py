import random
import requests
import json
from bs4 import BeautifulSoup

url = 'https://www.imdb.com/chart/top'

def main():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    response = requests.get(url, headers=headers)
    html = response.text

    soup = BeautifulSoup(html, 'html.parser')
    
    # Procura por todos os scripts JSON-LD
    script_tags = soup.find_all('script', {'type': 'application/ld+json'})
    
    if script_tags:
        for script_tag in script_tags:
            try:
                data = json.loads(script_tag.string)
                # Verifica se tem itemListElement (é a lista de filmes)
                if 'itemListElement' in data:
                    rd = random.randrange(0, len(data['itemListElement']))
                    movie_name = data['itemListElement'][rd]['item']['name']
                    movie_position = data['itemListElement'][rd].get('position', rd + 1)    
                    print(f"{movie_position}. {movie_name}")
                    break
            except:
                pass
    else:
        print("Não encontrou nenhum JSON-LD")

if __name__ == '__main__':
    main()