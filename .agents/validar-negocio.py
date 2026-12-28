import json
import re
import sys

REGLAS = [
    (r"catch\s*\([^)]*\)\s*\{(?:\s|//[^\n]*|/\*.*?\*/)*\}", "Bloque catch vacio"),
    (r"throw\s+new\s+(?:java\.lang\.)?Exception\s*\(", "Exception generica"),
    (r"catch\s*\(\s*(?:final\s+)?(?:java\.lang\.)?(?:Throwable|Error)\b", "Catch de Throwable o Error"),
]
RUTAS = {"path", "file_path", "TargetFile"}
CODIGO = {"content", "replacement", "CodeContent", "ReplacementContent"}


def buscar(dato, claves):
    if isinstance(dato, dict):
        for clave, valor in dato.items():
            if clave in claves and isinstance(valor, str):
                yield valor
            else:
                yield from buscar(valor, claves)
    elif isinstance(dato, list):
        for item in dato:
            yield from buscar(item, claves)


entrada = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
es_cursor = "tool_input" in entrada
args = entrada["tool_input"] if es_cursor else entrada.get("toolCall", {}).get("args", {})

errores = []
if any(ruta.endswith(".java") for ruta in buscar(args, RUTAS)):
    codigo = "\n".join(buscar(args, CODIGO))
    errores = [msg for patron, msg in REGLAS if re.search(patron, codigo, re.DOTALL)]

decision = "deny" if errores else "allow"
salida = {"permission" if es_cursor else "decision": decision}
if errores:
    salida["agent_message" if es_cursor else "reason"] = ", ".join(errores)
print(json.dumps(salida))