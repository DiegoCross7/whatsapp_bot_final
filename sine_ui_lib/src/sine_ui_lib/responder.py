import time

def enviar_respuesta(page, texto):
    """
    Envía un mensaje de texto al chat activo.
    
    Args:
        page: La página de Playwright
        texto: El texto a enviar
    
    Returns:
        bool: True si se envió correctamente, False si falló
    """
    try:
        print(f"[ENVIANDO] Preparando mensaje: '{texto}'")
        
        # Selector más específico para el área de texto de WhatsApp
        # Puede ser uno de estos selectores dependiendo de la versión
        selectores = [
            'div[contenteditable="true"][data-tab="10"]',  # Selector más específico
            'div[contenteditable="true"][role="textbox"]',  # Selector por rol
            'div[contenteditable="true"]',  # Selector genérico
            '[data-testid="conversation-compose-box-input"]'  # Selector por test-id
        ]
        
        caja = None
        for selector in selectores:
            try:
                caja = page.locator(selector)
                if caja.is_visible():
                    print(f"[DEBUG] Usando selector: {selector}")
                    break
            except:
                continue
        
        if not caja or not caja.is_visible():
            print("[ERROR] No se encontró la caja de texto")
            return False
        
        # Hacer clic en la caja de texto
        caja.click()
        time.sleep(0.5)
        
        # Limpiar el contenido anterior (si lo hay)
        caja.fill("")
        time.sleep(0.2)
        
        # Escribir el nuevo texto
        caja.type(texto, delay=50)  # Delay para simular escritura natural
        time.sleep(0.5)
        
        # Enviar el mensaje
        caja.press("Enter")
        time.sleep(1)
        
        # Verificar que el mensaje se envió (esperar un poco más)
        print("[DEBUG] Verificando que el mensaje se procesó...")
        time.sleep(3)  # Dar tiempo extra para que WhatsApp procese el envío
        
        # Opcional: verificar que la caja se limpió (indica envío exitoso)
        try:
            contenido = caja.text_content()
            if not contenido or contenido.strip() == "":
                print("[DEBUG] Caja de texto limpia - envío confirmado")
            else:
                print(f"[DEBUG] Contenido restante en caja: '{contenido}'")
        except:
            pass
        
        print(f"[OK] Mensaje enviado: '{texto}'")
        return True
        
    except Exception as e:
        print(f"[ERROR] No se pudo enviar el mensaje: {e}")
        return False
