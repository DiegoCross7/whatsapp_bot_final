# Ejemplo usando la clase WhatsAppBot (Recomendado)
from sine_ui_lib import WhatsAppBot

def ejemplo_clase():
    """Ejemplo usando la clase WhatsAppBot - Más fácil y organizado"""
    
    # Crear el bot con context manager (se cierra automáticamente)
    with WhatsAppBot(headless=False) as bot:
        
        # 1. Iniciar navegador
        if not bot.iniciar():
            print("Error al iniciar el bot")
            return
        
        # 2. Hacer login
        if not bot.login():
            print("Error en el login")
            return
        
        # 3. Ejecutar flujo automático completo
        # Esto busca el chat, espera "hola" y responde "hola"
        exito = bot.flujo_automatico(
            nombre_chat="LIZ",
            mensaje_esperar="hola", 
            respuesta="hola",
            usar_busqueda=False  # True para usar barra de búsqueda
        )
        
        if exito:
            print("🎉 Flujo completado exitosamente!")
        else:
            print("❌ Error en el flujo")

# Ejemplo usando funciones individuales (Método anterior)
from sine_ui_lib import buscar_chat, wait_for_message, enviar_respuesta
from playwright.sync_api import sync_playwright
import time

def ejemplo_funciones():
    """Ejemplo usando funciones individuales - Más control manual"""
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://web.whatsapp.com/")

        # Login manual
        print("Escanea el QR...")
        page.wait_for_selector("canvas[aria-label*='Scan']", state="detached", timeout=60000)
        time.sleep(2)

        # Buscar chat
        if buscar_chat(page, "LIZ"):
            print("Chat encontrado")
            
            # Esperar mensaje
            if wait_for_message(page, "hola"):
                print("Mensaje recibido")
                
                # Responder
                if enviar_respuesta(page, "hola"):
                    print("Respuesta enviada")
        
        browser.close()

if __name__ == "__main__":
    print("=== Ejemplo con Clase WhatsAppBot ===")
    ejemplo_clase()
    
    # Descomenta para probar el método con funciones
    # print("\n=== Ejemplo con Funciones Individuales ===")
    # ejemplo_funciones()
