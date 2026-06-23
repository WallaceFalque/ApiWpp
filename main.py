from dotenv import load_dotenv
from supabase import create_client
import os

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

response = (
    supabase
    .table("contatos")
    .select("*")
    .execute()
)

for contato in response.data:
    mensagem = f"Olá, {contato['nome']} tudo bem com você?"
    print(mensagem)