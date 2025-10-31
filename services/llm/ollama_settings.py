import json
import requests
from config.settings import page_settings

def context_to_string(context):
    if not context:
        return "Ninguna conversación previa."

    formatted_messages = []
    for i, message in enumerate(context):
        if i % 2 == 0:
            formatted_messages.append(f"Usuario: {message}")
        else:
            formatted_messages.append(f"Asistente: {message}")

    return " | ".join(formatted_messages)

def query_llama_local(user_prompt, context=page_settings.manager.current_context):
    """
    Consulta a Llama 3.2:3b ejecutándose localmente via Ollama
    """
    url = "http://localhost:11434/api/generate"

    print("context_tracker") # DEBUG
    print(page_settings.manager.context_tracker) # DEBUG

    full_prompt = context.format(
        prompt=user_prompt,
        previous_context=context_to_string(
        page_settings.manager.context_tracker
        )
    )

    print("\n\nfull_prompt") # DEBUG
    print(full_prompt) # DEBUG

    payload = {
        "model": "llama3.2:3b",
        "prompt": full_prompt,
        "stream": True,
        "options": {
            "temperature": 0.33, # nivel de aleatoriedad (creatividad)
            "top_p": 0.33, # nucleus sampling: considera el top p% de palabras más probables (diversidad)
        }
    }

    try:
        with requests.post(url, json=payload, stream=True) as r:
            r.raise_for_status()
            for line in r.iter_lines():
                if line:
                    data = json.loads(line.decode("utf-8"))
                    if "response" in data:
                        yield data["response"]
    except requests.exceptions.RequestException as e:
        return f"Error de conexión: {e}"
