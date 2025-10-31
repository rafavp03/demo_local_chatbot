# Demo Chatbot con Ollama y Flet

##### Descripción

Demo de una interfaz de chat desarrollada en `flet` que utiliza un modelo de Ollama desplegado localmente. Proyecto experimental para integrar un LLM local en una UI ligera.

##### Dependencias (requirements.txt)

- flet~=0.28.3
- requests~=2.32.5

##### Ejecución

- Asegurarse de que Ollama esté corriendo localmente con el modelo requerido (llama3.2:3b).
- Se puede cambiar el modelo en `services/llm/ollama_settings.py`.
- Ejecutar la app:
  - `python main.py`

##### Estructura principal

- `main.py` — punto de entrada de la app (usa `flet`).  
- `config/` — constantes y `page_settings`.  
- `ui/` — componentes y vistas de la interfaz (`ui/llm_chat_screen/views/llm_chat_view.py`, `ui/main_components/`).  
- `services/llm/` — lógica de interacción con Ollama y gestión de contexto (`context_manager.py`, `ollama_settings.py`, `prompts.py`).

##### Notas

- Los prints verifican que `page_settings` y la instancia del gestor de contexto se están compartiendo correctamente entre módulos para que el `context_tracker` aporte el historial al prompt.  
- Para detalles de instalación y uso de Ollama, consultar la documentación oficial de Ollama.