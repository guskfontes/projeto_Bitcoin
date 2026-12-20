from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # <--- Import novo
import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "investimentos.db"

app = FastAPI(
    title="API Bitcoin Tracker",
    description="API do Gustavo Fontes",
    version="1.0.0"
)

# --- CONFIGURAÇÃO DO CORS (O Porteiro) ---
# Isso libera o React para ler os dados da sua API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Libera geral
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_data_from_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        query = "SELECT * FROM bitcoin_history ORDER BY date DESC"
        df = pd.read_sql(query, conn)
        conn.close()
        return df.to_dict(orient="records")
    except Exception as e:
        return {"erro": str(e)}

@app.get("/")
def read_root():
    return {"Mensagem": "API Online e com CORS liberado! 🚀"}

@app.get("/bitcoin")
def get_bitcoin():
    return get_data_from_db()