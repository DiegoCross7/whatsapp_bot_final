import time

def wait_for_message(page, texto_esperado="hola", timeout=300000):
    """
    Espera a que llegue un mensaje específico en el chat activo.
    
    Args:
        page: La página de Playwright
        texto_esperado: El texto que debe contener el mensaje (por defecto "hola")
        timeout: Tiempo máximo de espera en milisegundos (5 minutos por defecto)
    
    Returns:
        bool: True si encuentra el mensaje, False si timeout
    """
    print(f"[ESPERANDO] Buscando mensaje que contenga: '{texto_esperado}'")
    
    start_time = time.time() * 1000  # Convertir a milisegundos
    texto_esperado_lower = texto_esperado.lower()
    ultimo_mensaje_visto = ""
    
    while (time.time() * 1000 - start_time) < timeout:
        try:
            # Múltiples estrategias para encontrar mensajes
            message_selectors = [
                # Estrategia 1: Mensajes con clase selectable-text (¡FUNCIONA!)
                '.selectable-text',
                
                # Estrategia 2: Mensajes específicos (backup)
                'span[dir="ltr"]._ao3e.selectable-text',
                
                # Estrategia 3: Cualquier span con texto
                'span[dir="ltr"]',
                
                # Estrategia 4: Mensajes en contenedor de conversación (si existe)
                '[data-testid="conversation-panel-messages"] span',
                
                # Estrategia 5: Búsqueda amplia de spans con texto
                'span:has-text("")'
            ]
            
            mensajes_encontrados = False
            for selector in message_selectors:
                try:
                    mensajes = page.locator(selector)
                    count = mensajes.count()
                    
                    if count > 0:
                        print(f"[DEBUG] Encontrados {count} mensajes con selector: {selector[:50]}...")
                        mensajes_encontrados = True
                        
                        # Revisar los últimos 10 mensajes para mayor cobertura
                        start_index = max(0, count - 10)
                        
                        for i in range(start_index, count):
                            try:
                                mensaje = mensajes.nth(i)
                                if mensaje.is_visible():
                                    texto_mensaje = mensaje.inner_text().strip().lower()
                                    
                                    # Solo mostrar mensajes nuevos (evitar spam en logs)
                                    if texto_mensaje and texto_mensaje != ultimo_mensaje_visto:
                                        print(f"[DEBUG] Mensaje nuevo: '{texto_mensaje[:50]}...'")
                                        ultimo_mensaje_visto = texto_mensaje
                                    
                                    if texto_mensaje and texto_esperado_lower in texto_mensaje:
                                        print(f"[ENCONTRADO] Mensaje contiene '{texto_esperado}': '{texto_mensaje}'")
                                        return True
                            except Exception as e:
                                continue
                        
                        break  # Si encontró mensajes con este selector, no probar otros
                        
                except Exception as e:
                    print(f"[DEBUG] Selector falló: {selector[:30]}... - {e}")
                    continue
            
            if not mensajes_encontrados:
                # Si no encuentra mensajes, verificar que estamos en un chat
                print("[DEBUG] No se encontraron mensajes, verificando que estamos en un chat...")
                
                chat_indicators = [
                    'div[contenteditable="true"][data-tab="10"]',  # Caja de texto del chat (¡FUNCIONA!)
                    '.selectable-text',  # Mensajes (¡FUNCIONA!)
                    '[data-testid="conversation-header"]',  # Header si existe
                    '[data-testid="conversation-panel-messages"]'  # Panel si existe
                ]
                
                in_chat = False
                for indicator in chat_indicators:
                    try:
                        if page.locator(indicator).is_visible():
                            in_chat = True
                            break
                    except:
                        continue
                
                if not in_chat:
                    print("[ERROR] No estamos en un chat. Asegurate de que el chat esté abierto.")
                    return False
            
            # Esperar antes de revisar nuevamente
            time.sleep(2)
            
        except Exception as e:
            print(f"[DEBUG] Error general buscando mensajes: {e}")
            time.sleep(3)
    
    print(f"[TIMEOUT] No se encontró el mensaje '{texto_esperado}' en {timeout/1000} segundos")
    return False
