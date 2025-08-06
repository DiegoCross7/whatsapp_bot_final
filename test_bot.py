# Versión de prueba del bot para debugging
from sine_ui_lib import WhatsAppBot

def test_bot():
    """
    Versión de prueba del bot para verificar que todo funcione.
    """
    
    print("=== Test WhatsApp Bot ===")
    print("IMPORTANTE: Asegurate de tener un chat llamado 'LIZ' en WhatsApp")
    print("O cambia el nombre en el código por uno que tengas")
    
    try:
        with WhatsAppBot(headless=False) as bot:
            
            # 1. Iniciar
            print("\n[1/5] Iniciando navegador...")
            if not bot.iniciar():
                print("[ERROR] No se pudo iniciar")
                return
            
            # 2. Login
            print("\n[2/5] Esperando QR scan...")
            if not bot.login():
                print("[ERROR] Login falló")
                return
            
            # 3. Listar chats visibles (para debugging)
            print("\n[3/5] Verificando chats disponibles...")
            
            # Esperar un poco más para que los chats se carguen
            import time
            time.sleep(3)
            
            # Múltiples selectores para encontrar chats
            chat_selectors = [
                '[data-testid="chat-list"] div[role="button"]',
                '[data-testid="conversations-list"] div[role="button"]',
                'div[data-animate-chat-list] div[role="button"]',
                'div[role="application"] div[role="button"]',
                'div[role="button"][aria-label]'  # Cualquier botón con aria-label
            ]
            
            chats_encontrados = False
            for selector in chat_selectors:
                try:
                    chats = bot.page.locator(selector)
                    count = chats.count()
                    
                    if count > 0:
                        print(f"[DEBUG] Usando selector: {selector}")
                        print(f"[DEBUG] Se encontraron {count} chats en la lista")
                        chats_encontrados = True
                        
                        # Mostrar algunos nombres de chats para ayudar al usuario
                        for i in range(min(10, count)):  # Mostrar hasta 10 chats
                            try:
                                chat = chats.nth(i)
                                if chat.is_visible():
                                    aria_label = chat.get_attribute("aria-label")
                                    if aria_label and len(aria_label) > 0:
                                        # Extraer el nombre del chat (primera palabra antes de la hora/info)
                                        palabras = aria_label.split()
                                        if palabras:
                                            nombre = palabras[0]
                                            print(f"[CHAT {i+1}] {nombre}")
                                        else:
                                            print(f"[CHAT {i+1}] (sin nombre)")
                                    else:
                                        # Intentar obtener texto interno
                                        texto = chat.inner_text()[:50] if chat.inner_text() else "(sin texto)"
                                        print(f"[CHAT {i+1}] {texto}")
                            except Exception as e:
                                print(f"[CHAT {i+1}] Error: {e}")
                        break
                except Exception as e:
                    print(f"[DEBUG] Selector {selector} falló: {e}")
                    continue
            
            if not chats_encontrados:
                print("[WARNING] No se encontraron chats con ningún selector")
                print("[INFO] Verificando el HTML de la página...")
                
                # Debugging adicional: verificar qué hay en la página
                try:
                    # Buscar cualquier div que contenga texto que parezca un chat
                    todos_botones = bot.page.locator('div[role="button"]')
                    count_botones = todos_botones.count()
                    print(f"[DEBUG] Total de botones en la página: {count_botones}")
                    
                    if count_botones > 0:
                        print("[DEBUG] Primeros 5 botones encontrados:")
                        for i in range(min(5, count_botones)):
                            try:
                                boton = todos_botones.nth(i)
                                if boton.is_visible():
                                    aria_label = boton.get_attribute("aria-label")
                                    texto = boton.inner_text()[:30] if boton.inner_text() else "(sin texto)"
                                    print(f"[BOTON {i+1}] aria-label: {aria_label[:50] if aria_label else 'None'}")
                                    print(f"           texto: {texto}")
                            except Exception as e:
                                print(f"[BOTON {i+1}] Error: {e}")
                except Exception as e:
                    print(f"[ERROR] Error en debugging adicional: {e}")
            
            # 4. Buscar chat específico
            print("\n[4/5] Buscando chat 'LIZ'...")
            # Cambiar aquí por el nombre de un chat que tengas
            CHAT_NAME = "LIZ"  # ⚠️ CAMBIA ESTO por un chat que realmente tengas
            
            if bot.buscar_chat(CHAT_NAME, usar_barra_busqueda=True):
                print(f"[OK] Chat '{CHAT_NAME}' encontrado!")
                
                # 5. Solo mostrar que está listo para esperar mensajes
                print(f"\n[5/5] Listo para esperar mensajes en '{CHAT_NAME}'")
                print(f"[INFO] Envía 'hola' desde otro dispositivo y el bot responderá")
                print(f"[INFO] El bot esperará por 30 segundos...")
                
                # Esperar mensaje por 30 segundos para prueba
                if bot.esperar_mensaje("hola", timeout_segundos=30):
                    print("[OK] Mensaje recibido!")
                    if bot.enviar_mensaje("¡Hola! Bot funcionando correctamente."):
                        print("[OK] Respuesta enviada!")
                    else:
                        print("[ERROR] No se pudo enviar respuesta")
                else:
                    print("[TIMEOUT] No se recibió mensaje en 30 segundos")
                    print("[INFO] Esto es normal si no enviaste 'hola'")
            else:
                print(f"[ERROR] No se encontró el chat '{CHAT_NAME}'")
                print("[CONSEJO] Cambia CHAT_NAME por un chat que realmente tengas")
            
            print("\n[COMPLETADO] Test terminado. Cerrando en 3 segundos...")
            import time
            time.sleep(3)
            
    except KeyboardInterrupt:
        print("\n[INTERRUMPIDO] Test cancelado por usuario")
    except Exception as e:
        print(f"\n[ERROR] Error en test: {e}")

if __name__ == "__main__":
    test_bot()
