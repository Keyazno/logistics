from supabase import create_client
from decouple import config

url = config("SUPABASE_URL")
key = config("SUPABASE_ANON_KEY")

supabase = create_client(url, key)
