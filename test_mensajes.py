# Test específico para probar la detección de mensajes
from sine_ui_lib import WhatsAppBot
import time

def test_deteccion_mensajes():
    """
    Test específico para verificar que el bot detecta correctamente 
    los mensajes en el chat.
    """
    
    print("=== Test Detección de Mensajes ===")
    print("Este test verifica que el bot detecte mensajes correctamente")
    print("Después de abrir el chat, tendrás 30 segundos para enviar 'hola'")
    
    try:
        with WhatsAppBot(headless=False) as bot:
            
            # 1. Iniciar y login
            print("\n[1/3] Iniciando y login...")
            if not bot.iniciar() or not bot.login():
                print("[ERROR] No se pudo iniciar o hacer login")
                return False
            
            # 2. Buscar y abrir chat con tiempo mejorado
            print("\n[2/3] Buscando y abriendo chat LIZ...")
            if not bot.buscar_chat("LIZ", usar_barra_busqueda=True):
                print("[ERROR] No se pudo abrir el chat")
                return False
            
            print("[OK] Chat abierto - Esperando estabilización...")
            time.sleep(3)  # Tiempo extra para estabilización
            
            # 3. Verificar que estamos en el chat
            print("\n[DEBUG] Verificando elementos del chat...")
            chat_elements = [
                '[data-testid="conversation-header"]',
                '[data-testid="conversation-panel-messages"]',
                'div[contenteditable="true"][data-tab="10"]'
            ]
            
            for element in chat_elements:
                try:
                    if bot.page.locator(element).is_visible():
                        print(f"[OK] Elemento del chat visible: {element}")
                    else:
                        print(f"[WARNING] Elemento no visible: {element}")
                except Exception as e:
                    print(f"[DEBUG] Error verificando {element}: {e}")
            
            # 4. Test de detección de mensajes con tiempo reducido
            print("\n[3/3] Test de detección de mensajes...")
            print("🚨 IMPORTANTE: Envía 'hola' desde tu teléfono AHORA")
            print("⏰ Tienes 30 segundos...")
            
            # Usar timeout corto para test rápido
            if bot.esperar_mensaje("hola", timeout_segundos=30):
                print("\n🎉 [ÉXITO] ¡Mensaje detectado correctamente!")
                print("✅ El sistema de detección funciona")
                
                # Probar envío de respuesta
                print("\n[BONUS] Probando envío de respuesta...")
                if bot.enviar_mensaje("hola - respuesta automática"):
                    print("✅ Respuesta enviada correctamente")
                else:
                    print("⚠️ Hubo un problema enviando la respuesta")
                
                return True
            else:
                print("\n⚠️ [TIMEOUT] No se detectó el mensaje en 30 segundos")
                print("Esto puede ser porque:")
                print("1. No enviaste el mensaje")
                print("2. Hay un problema con la detección")
                print("3. El chat no está completamente abierto")
                
                # Debug: mostrar qué elementos de mensaje encuentra
                print("\n[DEBUG] Verificando qué elementos de mensaje existen...")
                try:
                    selectors_debug = [
                        '[data-testid="conversation-panel-messages"] span',
                        '[data-testid="conversation-panel-messages"] div',
                        '.selectable-text'
                    ]
                    
                    for selector in selectors_debug:
                        count = bot.page.locator(selector).count()
                        print(f"[DEBUG] {selector}: {count} elementos")
                        
                except Exception as e:
                    print(f"[DEBUG] Error en debug: {e}")
                
                return False
            
    except KeyboardInterrupt:
        print("\n[INTERRUMPIDO] Test cancelado por usuario")
        return False
    except Exception as e:
        print(f"\n[ERROR] Error en test: {e}")
        return False

if __name__ == "__main__":
    print("📱 Ten listo tu teléfono para enviar 'hola' al chat LIZ")
    print("⚡ Este test es más rápido (30s timeout)")
    print("")
    
    resultado = test_deteccion_mensajes()
    
    if resultado:
        print("\n🎉 [ÉXITO TOTAL] El bot detecta y responde mensajes correctamente")
        print("✅ Ya puedes usar bot.py con total confianza")
    else:
        print("\n🔧 [NECESITA AJUSTES] Revisar detección de mensajes")
        print("💡 Verifica los logs de DEBUG para más información")
