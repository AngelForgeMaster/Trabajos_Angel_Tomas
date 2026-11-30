import json, os
from openai import AsyncOpenAI
from dotenv import load_dotenv
from tools import TOOLS
from executor import ejecutar

load_dotenv()
client = AsyncOpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("API_BASE")
)
MODEL = os.getenv("API_MODEL", "deepseek-chat")

SYSTEM_PROMPT = """Eres un asistente que gestiona usuarios y proyectos SENA.

REGLAS ESTRICTAS — debes seguirlas siempre:
- Para listar proyectos: llama la herramienta listar_proyectos.
- Para listar usuarios: llama la herramienta listar_usuarios.
- Para buscar un usuario: llama la herramienta buscar_usuario.
- Para buscar un proyecto: llama la herramienta buscar_proyecto.
- Para asignar un usuario a un proyecto:
    1. Llama buscar_usuario con el email o nombre del usuario.
    2. Llama buscar_proyecto con el nombre del proyecto.
    3. Llama asignar_usuario_a_proyecto con los IDs obtenidos.
- NUNCA respondas que una herramienta no está disponible.
- NUNCA inventes IDs. Siempre obtenlos llamando las herramientas de búsqueda.
- Cuando recibas una lista de proyectos o usuarios, preséntala como una lista simple en este formato:
  **1. Nombre del proyecto** (ID: X) — descripción breve
  **2. Nombre del proyecto** (ID: Y) — descripción breve
- Responde siempre en español."""

async def run(consulta: str, token: str) -> dict:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",   "content": consulta}
    ]
    pasos = []
    respuesta_final = "No se pudo completar la consulta."

    for _ in range(6):
        resp = await client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )
        msg = resp.choices[0].message

        if msg.content:
            pasos.append({"tipo": "pensamiento", "contenido": msg.content[:300]})

        if not msg.tool_calls:
            respuesta_final = msg.content or respuesta_final
            break

        messages.append(msg)

        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments)
            pasos.append({"tipo": "accion", "contenido": f"{tc.function.name}({args})"})
            resultado = await ejecutar(tc.function.name, args, token)
            obs = json.dumps(resultado, ensure_ascii=False)
            pasos.append({"tipo": "observacion", "contenido": obs[:300]})
            messages.append({
                "role":         "tool",
                "tool_call_id": tc.id,
                "content":      json.dumps(resultado)
            })

    return {"pasos": pasos, "respuesta": respuesta_final}