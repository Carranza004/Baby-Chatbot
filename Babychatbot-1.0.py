from datetime import datetime 

def baby_chatbot():
    diccionario = {
        "hola": "¡Hola! ¿En qué puedo ayudarte?",
        "¿qué puedes hacer?": "Puedo responder preguntas y mantener una conversación básica",  
        "¿cuál es tu nombre?": "Me llamo Baby Chat",
        "¿cómo funciona python?": "Python es un lenguaje de programación interpretado y de alto nivel",
        "¿qué hora es?": "Hoy son las " + datetime.now().strftime("%H:%M"),  
        "¿qué fecha es hoy?": "Hoy es " + datetime.now().strftime("%A, %B %d"),  
        "¿quién te creó?": "Fui creado por Isaac Carranza, estudiante de la Universidad Nacional Autónoma de Honduras (UNAH), cursando la clase de Inteligencia Artificial con el Ing. Hector Guevara.",  # ✅ Con tilde
    }
    
    def similitud_simple(texto1, texto2):
        palabras1 = set(texto1.lower().split())
        palabras2 = set(texto2.lower().split())
        comunes = palabras1.intersection(palabras2)
        return len(comunes) / max(len(palabras1), len(palabras2))
    
    def detectar_palabra_clave(usuario_input, diccionario):
        """Detecta si alguna palabra del usuario coincide con palabras clave del diccionario"""
        palabras_usuario = usuario_input.lower().split()
        
        for pregunta in diccionario:
            palabras_pregunta = pregunta.lower().split()
            
            for palabra_usuario in palabras_usuario:
                if len(palabra_usuario) > 3:  
                    for palabra_pregunta in palabras_pregunta:
                        if palabra_usuario in palabra_pregunta or palabra_pregunta in palabra_usuario:
                            return pregunta, 0.8  
        return None, 0

    print( "Bot: ¡Hola! soy baby chatbot, por ahora mi limite es responder preguntas simples y especificas entre las cuales están:" \
    "\n¿cuál es tu nombre?\n¿qué puedes hacer?\n¿cómo funciona python?\n¿qué hora es?\n¿qué fecha es hoy?\n¿quién te creó?, entre algunas otras..."
    "\nDime, ¿en qué puedo ayudarte hoy?"
    "\n(Escribe 'salir', 'adiós' o 'chao' para terminar la conversación)")
    
    contador = 0  # Contador de preguntas 
    
    while True:
        usuario = input("\nTú: ")
        
        if usuario.lower() in ["salir", "adiós", "chao"]:
            print(f"\nBot: ¡Hasta pronto! Respondí {contador} pregunta(s) en esta conversación.")
            break
        
       
        if contador >= 5: 
            print("\n" + "="*60)
            print("Bot: ⚠️ SE ACABÓ LA VERSIÓN GRATUITA ⚠️")
            print("Bot: Has alcanzado el límite de 5 preguntas gratuitas.")
            print("Bot: Si quieres continuar con el servicio, debes dar 2 puntos")
            print("     extra al creador del chat: Isaac Carranza")
            print("="*60)
            print("\nBot: ¡Gracias por usar Baby Chatbot!")
            break
        
        contador += 1  # Incrementa el contador
        
        pregunta_clave, sim_clave = detectar_palabra_clave(usuario, diccionario)
        
        mejor_pregunta = None
        mejor_similitud = 0
        
        # Si encontró palabra clave, hay que usarla
        if pregunta_clave:
            mejor_pregunta = pregunta_clave
            mejor_similitud = sim_clave
        else:
            # Si no, usa el método de similitud normal
            for pregunta in diccionario:
                sim = similitud_simple(usuario, pregunta)
                if sim > mejor_similitud:
                    mejor_similitud = sim
                    mejor_pregunta = pregunta
        
        if mejor_similitud > 0.3:
            print(f"\nBot: {diccionario[mejor_pregunta]}")
            print(f"[Pregunta {contador}/5 usada]")
        else:
            print("\nBot: No estoy seguro de cómo responder a eso. ¿Podrías reformular la pregunta?")
            print(f"[Pregunta {contador}/5 usada]")

baby_chatbot()