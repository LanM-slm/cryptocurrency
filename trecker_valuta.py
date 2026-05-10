import requests
import argparse

def add_args():
    parse = argparse.ArgumentParser(description='crypto')
    parse.add_argument('-c', '--crypto', required=True, help='Enter a name of cryptovalue')
    parse.add_argument('-p', '--parametr', choices=['price', 'market cap', 'volume', 'changes'],help='Enter what you want to view about the cryptocurrency')
    crypto = parse.parse_args()
    param = crypto.parametr
    crp = crypto.crypto
    return crp, param 

def open_url():
    try:
        api_key = 'a7cf5f43335a416898f47594d158002c'
        crp, param = add_args()
        crp = crp.upper()
        param = param.lower() if param else None
        headers = {'X-CMC_PRO_API_KEY': api_key}
        params = {'symbol': crp}
        url = 'https://pro-api.coinmarketcap.com/v3/cryptocurrency/quotes/latest'
        response = requests.get(url, params=params, headers=headers)
        data = response.json()
        item = data['data'][0]
        symbol = crp
        capitalization = item['quote'][0]['market_cap']
        volume = item['quote'][0]['volume_24h']
        changes = item['quote'][0]['percent_change_24h']
        price = item['quote'][0]['price']
        if param == 'price':
            print(f'Symbol: {crp}\nPrice: ${price:.2f}')
        elif param == 'market cap':
            print(f'Symbol: {symbol}\nMarket cap: {capitalization:.2f}')
        elif param == 'volume':
            print(f'Symbol: {symbol}\nVolume: {volume}B')
        elif param == 'changes':
            print(f'Symbol: {symbol}\n24h changes: {changes:.2f}%')
        elif not param:
            print(f'Symbol | Price | Market cap | Volume | 24h changes')
            print(f'{symbol} | ${price:.2f} | {capitalization:.2f} | {volume:.2f}B | {changes:.2f}%')
    except IndexError:
        print('Cryptocurrency not found. Please check the name and try again.')

open_url()