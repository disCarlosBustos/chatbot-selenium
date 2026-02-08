import random

def chatbot():
    print("¡Hola! Soy un chatbot simple.")
    print("Escribe 'salir' para terminar la conversación.\n")
    
    respuestas = {
        "hola": ["¡Hola! ¿Cómo estás?", "¡Hola! ¿En qué puedo ayudarte?", "¡Hey! ¿Qué tal?"],
        "como estas": ["Estoy bien, gracias por preguntar.", "¡Genial! ¿Y tú?", "Todo bien por aquí."],
        "adios": ["¡Hasta luego!", "¡Nos vemos!", "¡Que tengas un buen día!"],
        "nombre": ["Soy un chatbot creado en Python.", "Me llamo ChatBot 3000.", "Puedes llamarme Bot."],
    }
    
    while True:
        usuario = input("Tú: ").lower().strip()
        
        if usuario == "salir":
            print("ChatBot: ¡Hasta pronto!")
            break
        
        respuesta_encontrada = False
        for palabra_clave, respuestas_posibles in respuestas.items():
            if palabra_clave in usuario:
                print(f"ChatBot: {random.choice(respuestas_posibles)}")
                respuesta_encontrada = True
                break
        
        if not respuesta_encontrada:
            print("ChatBot: No entiendo. ¿Puedes reformular?")

if __name__ == "__main__":
    chatbot()
