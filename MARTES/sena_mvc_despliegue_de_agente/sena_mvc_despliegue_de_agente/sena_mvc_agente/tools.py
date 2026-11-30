TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "listar_usuarios",
            "description": "Lista todos los usuarios del sistema SENA.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "buscar_usuario",
            "description": "Busca usuario por nombre o email. SIEMPRE usarlo antes de crear o asignar. Retorna el ID del usuario.",
            "parameters": {
                "type": "object",
                "properties": {
                    "q": {"type": "string", "description": "Nombre o email del usuario"}
                },
                "required": ["q"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "crear_usuario",
            "description": "Crea un nuevo usuario. Solo si buscar_usuario no lo encontró.",
            "parameters": {
                "type": "object",
                "properties": {
                    "nombre":   {"type": "string"},
                    "email":    {"type": "string"},
                    "password": {"type": "string"},
                    "rol":      {"type": "string", "enum": ["admin", "instructor", "aprendiz"]}
                },
                "required": ["nombre", "email", "password", "rol"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "buscar_proyecto",
            "description": "Busca un proyecto por nombre. SIEMPRE usarlo antes de asignar un usuario a un proyecto. Retorna el ID del proyecto.",
            "parameters": {
                "type": "object",
                "properties": {
                    "nombre": {"type": "string", "description": "Nombre del proyecto a buscar"}
                },
                "required": ["nombre"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "listar_proyectos",
            "description": "Lista todos los proyectos disponibles en el sistema.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "crear_proyecto",
            "description": "Crea un nuevo proyecto en el sistema.",
            "parameters": {
                "type": "object",
                "properties": {
                    "nombre":      {"type": "string"},
                    "descripcion": {"type": "string"},
                    "ficha":       {"type": "string"}
                },
                "required": ["nombre", "descripcion", "ficha"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "asignar_usuario_a_proyecto",
            "description": "Asigna un usuario a un proyecto. SIEMPRE usar buscar_usuario para obtener usuario_id y buscar_proyecto para obtener proyecto_id antes de llamar esta herramienta.",
            "parameters": {
                "type": "object",
                "properties": {
                    "usuario_id":  {"type": "integer"},
                    "proyecto_id": {"type": "integer"}
                },
                "required": ["usuario_id", "proyecto_id"]
            }
        }
    }
]