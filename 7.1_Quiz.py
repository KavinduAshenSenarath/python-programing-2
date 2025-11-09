import requests
import json
import sys
sys.path.insert(0, 'bs4.zip')
from bs4 import BeautifulSoup

user_agent = {'User-agent': 'Mozilla/5.0'}

def compare_prices(product_laughs, product_glomark):
    try:
        # --- Laughs supermarket ---
        res_laughs = requests.get(product_laughs, headers=user_agent, timeout=3)
        soup_laughs = BeautifulSoup(res_laughs.text, 'html.parser')

        # Product name
        name_tag = soup_laughs.find('div', class_='product-name')
        if name_tag:
            h1 = name_tag.find('h1')
            if h1:
                product_name_laughs = ' '.join(h1.stripped_strings)
            else:
                product_name_laughs = name_tag.get_text(strip=True)
        else:
            product_name_laughs = "Unknown Product"

        # Product price
        price_tag = soup_laughs.find('span', id=lambda x: x and x.startswith('product-price-'))
        if price_tag:
            price_text = price_tag.get_text(strip=True)
            price_laughs = float(price_text.replace('Rs.', '').replace(',', '').strip())
        else:
            price_laughs = 0.0
  # --- Glomark supermarket ---
        res_glomark = requests.get(product_glomark, headers=user_agent, timeout=3)
        soup_glomark = BeautifulSoup(res_glomark.text, 'html.parser')

        script_tag = soup_glomark.find('script', type='application/ld+json')
        if script_tag:
            data = json.loads(script_tag.string)
            product_name_glomark = data['name']
            offers = data['offers']
            if isinstance(offers, list):
                price_glomark = float(offers[0]['price'])
            else:
                price_glomark = float(offers['price'])
        else:
            product_name_glomark = "Unknown Product"
            price_glomark = 0.0

        # --- Print Results (exact formatting) ---
        print(f"Laughs   {product_name_laughs} Rs.:  {price_laughs}")
        print(f"Glomark  {product_name_glomark} Rs.:  {price_glomark}")
  # --- Compare Prices ---
        diff = round(abs(price_laughs - price_glomark), 1)
        if price_laughs < price_glomark:
            print(f"Laughs is cheaper Rs.: {diff}")
        elif price_glomark < price_laughs:
            print(f"Glomark is cheaper Rs.: {diff}")
        else:
            print("Both prices are the same!")

    except requests.Timeout:
        print("Error: Request timed out")
    except Exception as e:
        print(f"Error: {e}")