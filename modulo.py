import json
import os

# Nombre del archivo donde guardaremos el conocimiento
FILE_NAME = "nuevas_respuestas.json"

# Cargar la base de conocimiento desde archivo (si existe)
def load_knowledge():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        # Respuestas iniciales
        return {
            "hola": "¡Hola! ¿Cómo estás?",
            "como estas": "Estoy bien, gracias. ¿Y tú?",
            "de que te gustaria hablar": "Podemos hablar de tecnología, música o lo que quieras."
        }

# Guardar la base de conocimiento en archivo
def save_knowledge(base):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(base, f, indent=4, ensure_ascii=False)

def main():
    knowledge_base = load_knowledge()

    print("=== Chat con Adquisición de Conocimiento ===")
    print("Escribe 'salir' para terminar la conversación.\n")

    while True:
        user_input = input("Tú: ").lower().strip()

        if user_input == "salir":
            print("Chat: ¡Hasta luego! 👋")
            break

        if user_input in knowledge_base:
            print("Chat:", knowledge_base[user_input])
        else:
            print("Chat: No entiendo eso... ¿qué debería responder?")
            new_response = input("Enséñame la respuesta: ").strip()
            knowledge_base[user_input] = new_response
            save_knowledge(knowledge_base)  # Guardar cada vez que aprende
            print("Chat: ¡Gracias! He aprendido algo nuevo.")

if __name__ == "__main__":
    main()
