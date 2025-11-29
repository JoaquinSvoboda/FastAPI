from fastapi import FastAPI


app = FastAPI() #Esto crea una instancia de la aplicación web.

@app.get("/")
async def root(): #async → significa que la función es asíncrona, lo que permite manejar muchas solicitudes sin bloquearse
    return{"message":"Hola, mundo!"} #FastAPI toma automáticamente ese diccionario y lo convierte a JSON, que es el formato estándar de las APIs.