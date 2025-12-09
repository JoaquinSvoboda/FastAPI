from fastapi import FastAPI
import zoneinfo
from datetime import datetime
from models import Customer, Transaction, Invoice

app = FastAPI() #Esto crea una instancia de la aplicación web.

@app.get("/")
async def root(): #async → significa que la función es asíncrona, lo que permite manejar muchas solicitudes sin bloquearse
    return{"message":"Hola, mundo!"} #FastAPI toma automáticamente ese diccionario y lo convierte a JSON, que es el formato estándar de las APIs.

country_timezones = {

    "AR": "America/Argentina/Buenos_Aires",

    "BR": "America/Sao_Paulo",

    "CL": "America/Santiago",

    "CO": "America/Bogota",

    "EC": "America/Guayaquil",

    "PE": "America/Lima",

    "UY": "America/Montevideo",

    "VE": "America/Caracas"

}

@app.get("/time/{iso_code}")
async def time(iso_code: str):
    iso = iso_code.upper()
    timezone_str = country_timezones.get(iso)
    tz = zoneinfo.ZoneInfo(timezone_str)
    return {"time": datetime.now(tz)}

@app.post("/customers")
async def create_customer(customer_data: Customer):
    return customer_data

@app.post("/transactions")
async def create_transaction(transaction_data: Transaction):
    return transaction_data

@app.post("/invoices")
async def create_invoice(invoice_data: Invoice):
    return invoice_data
