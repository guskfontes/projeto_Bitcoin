import requests
import pandas as pd
import sqlite3
import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "investimentos.db"

def extract_data():
    url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
    params = {
        'vs_currency': 'brl',
        'days': '30',
        'interval': 'daily'
    }
    response = requests.get(url, params=params)
    data = response.json()
    return data['prices']

def transform_data(data):
    df = pd.DataFrame(data, columns=['timestamp', 'price'])
    df['date'] = pd.to_datetime(df['timestamp'], unit='ms').dt.date
    df = df[['date', 'price']]
    return df

def load_data(df):
    conn = sqlite3.connect(DB_PATH)
    df.to_sql('bitcoin_history', conn, if_exists='replace', index=False)
    conn.close()
    print("✅ Dados salvos com sucesso no banco de dados!")

if __name__ == "__main__":
    data = extract_data()
    df = transform_data(data)
    load_data(df)