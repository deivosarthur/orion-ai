from src.assistant.rag_assistant import RAGAssistant

print("Iniciando asistente...\n")

assistant = RAGAssistant()

print("Asistente listo.\n")

pregunta = "¿Cuántos días de vacaciones corresponden?"

print(f"Pregunta: {pregunta}\n")

respuesta = assistant.preguntar(pregunta)

print("Respuesta:\n")

print(respuesta)