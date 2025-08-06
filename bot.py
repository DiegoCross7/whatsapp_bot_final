# Ejemplo moderno usando la clase WhatsAppBot
from sine_ui_lib import WhatsAppBot

def main():
    """
    Flujo principal del bot usando la nueva clase WhatsAppBot.
    Más simple, robusto y fácil de mantener.
    """
    
    print("=== WhatsApp Bot Automatizado ===")
    print("Presiona Ctrl+C para detener en cualquier momento")
    
    try:
        # Crear el bot con context manager (se cierra automáticamente)
        with WhatsAppBot(headless=False) as bot:
            
            # 1➡️ Iniciar navegador
            print("\n[1/4] Iniciando navegador...")
            if not bot.iniciar():
                print("[ERROR] No se pudo iniciar el navegador")
                return False
            
            # 2➡️ Login vía QR
            print("\n[2/4] Esperando login...")
            if not bot.login():
                print("[ERROR] Error en el login")
                return False
            
            # 3➡️ Ejecutar flujo automático
            print("\n[3/4] Ejecutando flujo automático...")
            
            # Configuración del bot
            CHAT_NAME = "LIZ"  # Cambia por el nombre del chat que quieras
            MENSAJE_ESPERAR = "hola"  # Mensaje que activará la respuesta
            RESPUESTA = "hola"  # Respuesta automática
            USAR_BUSQUEDA = True  # True para usar barra de búsqueda
            
            exito = bot.flujo_automatico(
                nombre_chat=CHAT_NAME,
                mensaje_esperar=MENSAJE_ESPERAR,
                respuesta=RESPUESTA,
                usar_busqueda=USAR_BUSQUEDA
            )
            
            # 4➡️ Resultado
            if exito:
                print("\n[4/4] [OK] Flujo completado exitosamente!")
                print(f"    [CHAT] {CHAT_NAME}")
                print(f"    [ESPERABA] '{MENSAJE_ESPERAR}'")
                print(f"    [RESPONDIO] '{RESPUESTA}'")
            else:
                print("\n[4/4] [ERROR] Error en el flujo automatico")
                return False
            
            # Mantener el navegador abierto un momento para asegurar el envío
            print("\n[COMPLETADO] Proceso completado. Esperando 10 segundos para confirmar envío...")
            import time
            time.sleep(10)
            print("[INFO] Navegador se cerrará ahora.")
            
            return True
            
    except KeyboardInterrupt:
        print("\n\n[INTERRUMPIDO] Proceso interrumpido por el usuario")
        return False
    except Exception as e:
        print(f"\n[ERROR] Error inesperado: {e}")
        return False

# Método anterior (para referencia)
def main_metodo_anterior():
    """
    Método anterior usando funciones individuales.
    Mantener para compatibilidad pero se recomienda usar la clase.
    """
    from playwright.sync_api import sync_playwright
    import time
    from sine_ui_lib import buscar_chat, wait_for_message, enviar_respuesta

    def esperar_qr(page):
        """Espera a que escanees el QR y desaparezca el canvas."""
        print("[ESPERANDO] Esperando que escanees el QR...")
        page.wait_for_selector("canvas[aria-label*='Scan']", state="detached", timeout=60000)
        print("[OK] QR escaneado, sesion iniciada.")

    def cerrar_popup_nuevo_aspecto(page):
        """Cierra el popup de 'Continuar' si aparece."""
        print("[VERIFICANDO] Verificando popup de nuevo aspecto...")
        while True:
            try:
                boton = page.locator("button:has-text('Continuar')")
                if boton.is_visible():
                    boton.click()
                    print("[OK] Popup cerrado.")
                    break
            except Exception:
                pass
            time.sleep(1)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://web.whatsapp.com/")

        # 1️⃣ Login vía QR
        esperar_qr(page)

        # 2️⃣ Cerrar popup si aparece
        cerrar_popup_nuevo_aspecto(page)
        
        # Esperar un momento para que la página se estabilice
        time.sleep(2)

        # 3️⃣ Buscar chat
        chat_name = "LIZ"
        print(f"[BUSCANDO] Intentando abrir el chat '{chat_name}'...")
        
        if not buscar_chat(page, chat_name):
            print(f"[ERROR] No pude abrir el chat '{chat_name}'")
            print("[INFO] Asegurate de que el chat exista y este visible en la lista")
            browser.close()
            return
        print(f"[OK] Chat '{chat_name}' abierto")

        # 4️⃣ Esperar mensaje "hola"
        print("[ESPERANDO] Esperando que llegue un mensaje con 'hola'...")
        if wait_for_message(page, "hola"):
            print("[OK] Mensaje 'hola' recibido!")
        else:
            print("[TIMEOUT] No se recibió el mensaje esperado")
            browser.close()
            return

        # 5️⃣ Enviar respuesta automática
        print("[RESPONDIENDO] Enviando respuesta automática...")
        if enviar_respuesta(page, "hola"):
            print("[OK] Respuesta enviada correctamente")
        else:
            print("[ERROR] No se pudo enviar la respuesta")

        # 6️⃣ Finalizar
        print("[COMPLETADO] Respuesta enviada. Cerrando navegador en 2s...")
        time.sleep(2)
        browser.close()

if __name__ == "__main__":
    # Usar el método moderno por defecto
    main()
    
    # Descomentar para usar el método anterior
    # main_metodo_anterior()
