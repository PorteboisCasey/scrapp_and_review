import requests
from bs4 import BeautifulSoup

all_review  = []

for numero_page in range(1, 11):
    url  = f"https://fr.trustpilot.com/review/www.sfr.fr?page={numero_page}"



    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        print("Connexion reussi")
        soup = BeautifulSoup(response.text, 'html.parser')

        commentaires = soup.find_all(class_= "CDS_Typography_body-l__8be6e7")

        print(f"Nombre de commentaires trouve : {len(commentaires)}")
        
        print( "-" * 30)

        for i, commentaires in enumerate(commentaires[:30]):
            print(f"commentaires #{i + 1} :")
            print(commentaires.text)
            print("-" * 30)

    else:
        print(f"erreur : {response.status_code}")