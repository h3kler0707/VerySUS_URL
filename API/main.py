from supabase import create_client, Client
from dotenv import load_dotenv
import os
from schema import *
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase = create_client(url,key)

app = FastAPI(
    title="URL_API"
)

@app.post("/register")
def register(payload: registerRequest):
    try:
        response = supabase.table("URL_keys").select("*").order("key", desc=True).limit(1).execute()
        url_key = int(response.data[0]["key"])+4
        custom_name = payload.custom_name.replace(" ","_")+"_"+str(url_key)
        response = supabase.table("URL_keys").insert({"key":url_key,"destination":payload.source_url}).execute()
        return urlResponse(url = custom_name)
    except Exception as e:
        raise HTTPException(status_code=404,detail=str(e))

@app.get("/{url}")
def get_url(url:str):
    try:
        url = url.split("_")
        url_key = url[-1]
        response = supabase.table("URL_keys").select("*").eq("key",url_key).execute()
        dest_url = response.data[0]["destination"]
        return RedirectResponse(url = dest_url,status_code=307)
    except Exception as e:
        raise HTTPException(status_code=404,detail=str(e))