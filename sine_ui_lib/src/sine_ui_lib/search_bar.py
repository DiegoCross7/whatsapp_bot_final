import time

def buscar_por_barra(page, nombre_contacto):
    """
    Busca un contacto usando la barra de búsqueda de WhatsApp.
    Útil para encontrar chats que no están visibles en la lista principal.
    
    Args:
        page: La página de Playwright
        nombre_contacto: El nombre del contacto a buscar
    
    Returns:
        bool: True si encuentra y abre el chat, False si no
    """
    try:
        print(f"[BUSCANDO] Usando barra de búsqueda para: '{nombre_contacto}'")
        
        # Estrategia 1: Buscar el icono de búsqueda y hacer clic
        search_selectors = [
            '[data-testid="search-button"]',
            '[aria-label*="Buscar"]',
            '[aria-label*="Search"]',
            'div[role="button"][title*="Buscar"]',
            'div[role="button"][title*="Search"]'
        ]
        
        search_button = None
        for selector in search_selectors:
            try:
                search_button = page.locator(selector)
                if search_button.is_visible():
                    print(f"[DEBUG] Encontrado botón de búsqueda: {selector}")
                    break
            except:
                continue
        
        if search_button and search_button.is_visible():
            search_button.click()
            time.sleep(1.5)
        else:
            print("[DEBUG] No se encontró botón de búsqueda, continuando...")
        
        # Estrategia 2: Buscar la caja de texto de búsqueda
        search_box_selectors = [
            '[data-testid="chat-list-search"]',
            'div[contenteditable="true"][data-tab="3"]',
            'input[type="text"][placeholder*="Buscar"]',
            'input[type="text"][placeholder*="Search"]',
            'div[contenteditable="true"][title*="Buscar"]',
            'div[contenteditable="true"][title*="Search"]',
            '[role="textbox"][placeholder*="Buscar"]'
        ]
        
        search_box = None
        for selector in search_box_selectors:
            try:
                search_box = page.locator(selector)
                if search_box.is_visible():
                    print(f"[DEBUG] Encontrada caja de búsqueda: {selector}")
                    break
            except:
                continue
        
        if search_box and search_box.is_visible():
            print(f"[DEBUG] Escribiendo en barra de búsqueda: '{nombre_contacto}'")
            
            # Intentar hacer clic con manejo robusto de errores
            try:
                search_box.click()
                print("[DEBUG] Clic normal en barra de búsqueda exitoso")
            except Exception as e:
                print(f"[DEBUG] Clic normal falló: {e}, intentando clic forzado...")
                try:
                    search_box.click(force=True)
                    print("[DEBUG] Clic forzado en barra de búsqueda exitoso")
                except Exception as e2:
                    print(f"[DEBUG] Clic forzado también falló: {e2}, usando JavaScript...")
                    # Última opción: usar JavaScript para hacer clic
                    search_box.evaluate("element => element.click()")
                    print("[DEBUG] Clic con JavaScript en barra de búsqueda")
            
            time.sleep(0.5)
            
            # Limpiar y escribir con manejo robusto
            try:
                search_box.fill("")
                time.sleep(0.3)
                search_box.type(nombre_contacto, delay=100)
                print(f"[DEBUG] Texto '{nombre_contacto}' escrito en barra de búsqueda")
            except Exception as e:
                print(f"[DEBUG] Error escribiendo texto: {e}, intentando método alternativo...")
                # Método alternativo: usar JavaScript para establecer el valor
                search_box.evaluate(f"element => {{ element.value = '{nombre_contacto}'; element.dispatchEvent(new Event('input', {{ bubbles: true }})); }}")
                print(f"[DEBUG] Texto '{nombre_contacto}' establecido con JavaScript")
            
            time.sleep(3)  # Esperar más tiempo para resultados
            
            # Estrategia 3: Buscar en los resultados
            result_selectors = [
                '[data-testid="search-results"]',
                '[data-testid="chat-list"]',
                'div[role="grid"]',
                'div[data-animate-chat-list]'
            ]
            
            results_area = None
            for selector in result_selectors:
                try:
                    results_area = page.locator(selector)
                    if results_area.is_visible():
                        print(f"[DEBUG] Encontrada área de resultados: {selector}")
                        break
                except:
                    continue
            
            if results_area and results_area.is_visible():
                # Buscar el resultado específico
                result_patterns = [
                    f'div[role="button"]:has-text("{nombre_contacto}")',
                    f'[title*="{nombre_contacto}"]',
                    f'[aria-label*="{nombre_contacto}"]'
                ]
                
                for pattern in result_patterns:
                    try:
                        contact_result = results_area.locator(pattern).first
                        if contact_result.is_visible():
                            print(f"[ENCONTRADO] Haciendo clic en resultado: '{nombre_contacto}'")
                            
                            # Intentar clic robusto
                            try:
                                contact_result.click()
                                print("[DEBUG] Clic normal en resultado exitoso")
                            except Exception as e:
                                print(f"[DEBUG] Clic normal falló: {e}, intentando clic forzado...")
                                try:
                                    contact_result.click(force=True)
                                    print("[DEBUG] Clic forzado en resultado exitoso")
                                except Exception as e2:
                                    print(f"[DEBUG] Clic forzado falló: {e2}, usando JavaScript...")
                                    contact_result.evaluate("element => element.click()")
                                    print("[DEBUG] Clic con JavaScript en resultado")
                            
                            time.sleep(2)
                            
                            # Cerrar la búsqueda completamente ANTES de verificar el chat
                            print("[DEBUG] Cerrando búsqueda INMEDIATAMENTE...")
                            
                            # Método 1: Intentar cerrar con botones específicos
                            close_selectors = [
                                '[data-testid="back"]',
                                '[aria-label*="Atrás"]',
                                '[aria-label*="Back"]',
                                '[data-testid="search-close"]',
                                'button[aria-label*="Cerrar"]',
                                '.x1c4vz4f.x2lah0s.xdl72j9.xdt5ytf.xpdipgo'  # Selector específico de botón cerrar
                            ]
                            
                            search_closed = False
                            for close_selector in close_selectors:
                                try:
                                    close_search = page.locator(close_selector)
                                    if close_search.is_visible():
                                        close_search.click(force=True)
                                        print(f"[DEBUG] Búsqueda cerrada con botón: {close_selector}")
                                        search_closed = True
                                        time.sleep(2)  # Esperar más tiempo
                                        break
                                except:
                                    continue
                            
                            # Método 2: Si no hay botón, usar Escape múltiples veces
                            if not search_closed:
                                print("[DEBUG] Cerrando búsqueda con Escape múltiple...")
                                for i in range(5):  # Más intentos
                                    page.keyboard.press("Escape")
                                    time.sleep(0.8)
                                    print(f"[DEBUG] Escape {i+1}/5")
                            
                            # Método 3: Hacer clic fuera de la búsqueda (en área vacía)
                            print("[DEBUG] Haciendo clic fuera de la búsqueda...")
                            try:
                                # Hacer clic en el área principal para salir de búsqueda
                                page.click('body', position={'x': 500, 'y': 400})
                                time.sleep(1)
                            except:
                                pass
                            
                            # Esperar extra para asegurar que el chat está completamente abierto
                            print("[DEBUG] Esperando 5 segundos para que el chat se abra completamente...")
                            time.sleep(5)
                            
                            # Verificar que estamos realmente en el chat CORRECTO
                            print(f"[DEBUG] Verificando que estamos en el chat '{nombre_contacto}'...")
                            
                            # Verificadores más robustos del chat abierto
                            chat_indicators = [
                                '[data-testid="conversation-header"]',
                                '[data-testid="conversation-panel-messages"]',
                                'div[contenteditable="true"][data-tab="10"]',  # Caja de texto del chat
                                '[data-testid="msg-container"]',  # Contenedor de mensajes
                                'div[role="application"]'  # Panel principal del chat
                            ]
                            
                            chat_open = False
                            for indicator in chat_indicators:
                                try:
                                    if page.locator(indicator).is_visible():
                                        print(f"[DEBUG] Chat confirmado abierto: {indicator}")
                                        chat_open = True
                                        break
                                except:
                                    continue
                            
                            # Verificación adicional: asegurar que NO estamos en la búsqueda
                            search_still_active = False
                            search_indicators = [
                                '[data-testid="search-results"]',
                                'div[contenteditable="true"][data-tab="3"]'  # Barra de búsqueda activa
                            ]
                            
                            for search_ind in search_indicators:
                                try:
                                    if page.locator(search_ind).is_visible():
                                        search_element = page.locator(search_ind)
                                        # Si el elemento está visible y tiene foco/contenido, aún está en búsqueda
                                        if search_element.input_value() or search_element.text_content():
                                            search_still_active = True
                                            print(f"[WARNING] Aún en búsqueda activa: {search_ind}")
                                            break
                                except:
                                    continue
                            
                            # Verificación del título del chat
                            chat_title_correct = False
                            try:
                                # Buscar el título del chat actual
                                title_selectors = [
                                    '[data-testid="conversation-header"] span[title]',
                                    '[data-testid="conversation-header"] span',
                                    'header span[title]',
                                    'div[data-testid="conversation-panel-wrapper"] span'
                                ]
                                
                                for title_selector in title_selectors:
                                    title_elements = page.locator(title_selector).all()
                                    for title_elem in title_elements:
                                        try:
                                            title_text = title_elem.text_content()
                                            if title_text and nombre_contacto.lower() in title_text.lower():
                                                print(f"[DEBUG] Título del chat confirmado: '{title_text}'")
                                                chat_title_correct = True
                                                break
                                        except:
                                            continue
                                    if chat_title_correct:
                                        break
                            except Exception as e:
                                print(f"[DEBUG] No se pudo verificar título del chat: {e}")
                            
                            if chat_open and not search_still_active:
                                if chat_title_correct:
                                    print(f"[OK] Chat '{nombre_contacto}' completamente abierto y verificado")
                                    return True
                                else:
                                    print(f"[OK] Chat abierto (título no verificado pero indicadores positivos)")
                                    return True
                            else:
                                if search_still_active:
                                    print(f"[ERROR] Aún en búsqueda activa, no en chat real")
                                else:
                                    print(f"[ERROR] Chat no confirmado como abierto")
                                return False
                    except Exception as e:
                        print(f"[DEBUG] Patrón {pattern} falló: {e}")
                        continue
        
        print(f"[ERROR] No se pudo encontrar '{nombre_contacto}' en la búsqueda")
        return False
        
    except Exception as e:
        print(f"[ERROR] Error en búsqueda por barra: {e}")
        return False
