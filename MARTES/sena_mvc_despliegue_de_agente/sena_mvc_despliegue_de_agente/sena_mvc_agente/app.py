import asyncio, httpx, os, streamlit as st
from dotenv import load_dotenv
from agent import run

load_dotenv()

st.set_page_config(page_title="Agente SENA", page_icon="🎓", layout="centered")
st.title("🎓 Agente IA – Gestión de Usuarios SENA")

# ── Sesión ──────────────────────────────────────────────────────────────────
if "token" not in st.session_state:
    st.session_state.token = None
if "historial" not in st.session_state:
    st.session_state.historial = []
if "loop" not in st.session_state:
    st.session_state.loop = asyncio.new_event_loop()

# ── Login ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("🔐 Autenticación")
    email    = st.text_input("Email",    value="admin@sena.edu.co")
    password = st.text_input("Password", value="Admin123*", type="password")

    if st.button("Iniciar sesión", use_container_width=True):
        async def login():
            async with httpx.AsyncClient() as c:
                r = await c.post(
                    f"{os.getenv('BACKEND_URL','http://localhost:8080')}/login",
                    data={"username": email, "password": password}
                )
                return r
        try:
            resp = st.session_state.loop.run_until_complete(login())
            if resp.status_code == 200:
                st.session_state.token = resp.json()["access_token"]
                st.success("✅ Sesión iniciada")
            else:
                st.error(f"❌ Error {resp.status_code}: {resp.text}")
        except Exception as e:
            st.error(f"❌ {e}")

    if st.session_state.token:
        st.success("🟢 Conectado")
        if st.button("Cerrar sesión", use_container_width=True):
            st.session_state.token = None
            st.session_state.historial = []
            st.rerun()

# ── Chat ─────────────────────────────────────────────────────────────────────
if not st.session_state.token:
    st.info("Inicia sesión en el panel lateral para usar el agente.")
    st.stop()

# Mostrar historial
for msg in st.session_state.historial:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input del usuario
consulta = st.chat_input("Escribe tu consulta…")

if consulta:
    # Mostrar mensaje del usuario
    st.session_state.historial.append({"role": "user", "content": consulta})
    with st.chat_message("user"):
        st.markdown(consulta)

    # Ejecutar agente
    with st.chat_message("assistant"):
        with st.spinner("Procesando…"):
            pasos_placeholder = st.empty()

            async def ejecutar_agente():
                return await run(consulta, st.session_state.token)

            try:
                resultado = st.session_state.loop.run_until_complete(ejecutar_agente())

                # Mostrar pasos ReAct


                if resultado.get("pasos"):
                    with st.expander("🔍 Razonamiento del agente", expanded=False):
                        for p in resultado["pasos"]:
                            if p["tipo"] == "pensamiento":
                                st.info(f"💭 {p['contenido']}")
                            elif p["tipo"] == "accion":
                                st.code(p['contenido'], language="python")
                            elif p["tipo"] == "observacion":
                                st.success(f"📊 {p['contenido']}")

                respuesta = resultado.get("respuesta", "Sin respuesta.")
                st.markdown(respuesta)




                st.session_state.historial.append(
                    {"role": "assistant", "content": respuesta}
                )
            except Exception as e:
                st.error(f"❌ Error: {e}")