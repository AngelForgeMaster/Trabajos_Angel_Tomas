import asyncio, httpx, os
from dotenv import load_dotenv
from agent import run

load_dotenv()

async def obtener_token():
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{os.getenv('BACKEND_URL')}/login",
            data={"username": "admin@sena.edu.co",   # ← form-data, no json
                  "password": "Admin123*"}
        )
    print("STATUS:", r.status_code)
    print("RESPUESTA:", r.text)
    return r.json()["access_token"]

async def main():
    token = await obtener_token()
    await run("Lista todos los usuarios registrados.", token)
    await run("¿Existe algún usuario con email prueba@sena.edu.co?", token)
    await run("¿Cuántos usuarios hay en total?", token)

asyncio.run(main())