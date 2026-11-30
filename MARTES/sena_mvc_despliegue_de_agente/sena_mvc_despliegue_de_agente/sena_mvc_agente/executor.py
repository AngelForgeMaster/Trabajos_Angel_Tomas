import httpx, os

BACKEND = os.getenv("BACKEND_URL", "http://localhost:8080")

ALIAS = {
    "list_projects":    "listar_proyectos",
    "get_projects":     "listar_proyectos",
    "obtener_proyectos":"listar_proyectos",
    "search_project":   "buscar_proyecto",
    "find_project":     "buscar_proyecto",
    "list_users":       "listar_usuarios",
    "get_users":        "listar_usuarios",
    "search_user":      "buscar_usuario",
    "find_user":        "buscar_usuario",
    "create_user":      "crear_usuario",
    "create_project":   "crear_proyecto",
    "assign_user":      "asignar_usuario_a_proyecto",
}

async def ejecutar(nombre: str, args: dict, token: str) -> dict:
    nombre = ALIAS.get(nombre, nombre)
    h = {"Authorization": f"Bearer {token}"}
    async with httpx.AsyncClient() as c:

        if nombre == "listar_usuarios":
            r = await c.get(f"{BACKEND}/usuarios/", headers=h)
            try:
                return r.json()
            except Exception:
                return {"status_code": r.status_code, "texto": r.text}

        elif nombre == "buscar_usuario":
            r = await c.get(f"{BACKEND}/usuarios/", params={"q": args["q"]}, headers=h)
            try:
                return r.json()
            except Exception:
                return {"status_code": r.status_code, "texto": r.text}

        elif nombre == "crear_usuario":
            r = await c.post(f"{BACKEND}/usuarios/", json=args, headers=h)
            try:
                return r.json()
            except Exception:
                return {"status_code": r.status_code, "texto": r.text}

        elif nombre == "listar_proyectos":
            r = await c.get(f"{BACKEND}/proyectos/", headers=h)
            try:
                return r.json()
            except Exception:
                return {"status_code": r.status_code, "texto": r.text}

        elif nombre == "buscar_proyecto":
            r = await c.get(f"{BACKEND}/proyectos/", headers=h)
            try:
                proyectos = r.json()
                nombre_buscado = args["nombre"].lower()
                encontrados = [
                    p for p in proyectos
                    if nombre_buscado in p.get("nombre", "").lower()
                ]
                if encontrados:
                    return encontrados
                return {"mensaje": f"No se encontró ningún proyecto con el nombre '{args['nombre']}'"}
            except Exception:
                return {"status_code": r.status_code, "texto": r.text}

        elif nombre == "crear_proyecto":
            r = await c.post(f"{BACKEND}/proyectos/", json=args, headers=h)
            try:
                return r.json()
            except Exception:
                return {"status_code": r.status_code, "texto": r.text}

        elif nombre == "asignar_usuario_a_proyecto":
            pid = args["proyecto_id"]
            uid = args["usuario_id"]
            r = await c.post(
                f"{BACKEND}/proyectos/{pid}/asignar-usuario/{uid}",
                headers=h
            )
            try:
                return r.json()
            except Exception:
                return {"status_code": r.status_code, "texto": r.text}

        else:
            return {"error": f"Herramienta no implementada: {nombre}"}