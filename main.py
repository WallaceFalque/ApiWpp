import os
import requests
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
TOKEN = os.getenv("ZAPI_TOKEN")
CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")

url = f"https://api.z-api.io/instances/{INSTANCE_ID}/token/{TOKEN}/send-text"

contatos = (
    supabase
    .table("contatos")
    .select("*")
    .execute()
)

for contato in contatos.data:
    mensagem = f"Olá, {contato['nome']} tudo bem com você?"

    response = requests.post(
        url,
        headers={
            "Client-Token": CLIENT_TOKEN,
            "Content-Type": "application/json"
        },
        json={
            "phone": contato["telefone"],
            "message": mensagem
        }
    )
