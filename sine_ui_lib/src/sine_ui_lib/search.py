def buscar_chat(page, nombre_chat):
    """
    Busca y hace clic en un chat específico por nombre.
    Utiliza múltiples estrategias para encontrar el chat correcto.
    """
    import time
    
    # Esperar un poco para que la página esté lista
    time.sleep(2)
    
    print(f"[DEBUG] Buscando chat: '{nombre_chat}'")
    
    # Lista ampliada de selectores para encontrar chats
    estrategias_busqueda = [
        # Estrategia 1: Lista principal de chats
        {
            'nombre': 'Lista principal de chats',
            'contenedor': '[data-testid="chat-list"]',
            'elementos': 'div[role="button"]'
        },
        # Estrategia 2: Lista de conversaciones
        {
            'nombre': 'Lista de conversaciones',
            'contenedor': '[data-testid="conversations-list"]',
            'elementos': 'div[role="button"]'
        },
        # Estrategia 3: Área de conversaciones general
        {
            'nombre': 'Área de conversaciones',
            'contenedor': '[data-testid="conversations-layout"]',
            'elementos': 'div[role="button"]'
        },
        # Estrategia 4: Lista animada de chats
        {
            'nombre': 'Lista animada',
            'contenedor': 'div[data-animate-chat-list]',
            'elementos': 'div[role="button"]'
        },
        # Estrategia 5: Aplicación completa
        {
            'nombre': 'Aplicación completa',
            'contenedor': 'div[role="application"]',
            'elementos': 'div[role="button"]'
        },
        # Estrategia 6: Búsqueda global
        {
            'nombre': 'Búsqueda global',
            'contenedor': 'body',
            'elementos': 'div[role="button"][aria-label]'
        }
    ]
    
    for estrategia in estrategias_busqueda:
        try:
            print(f"[DEBUG] Probando estrategia: {estrategia['nombre']}")
            
            # Verificar si el contenedor existe
            contenedor = page.locator(estrategia['contenedor'])
            if not contenedor.is_visible():
                print(f"[DEBUG] Contenedor no visible: {estrategia['contenedor']}")
                continue
            
            # Buscar elementos dentro del contenedor
            elementos = contenedor.locator(estrategia['elementos'])
            count = elementos.count()
            print(f"[DEBUG] Encontrados {count} elementos en {estrategia['nombre']}")
            
            if count == 0:
                continue
            
            # Buscar por diferentes métodos
            metodos_busqueda = [
                f':has-text("{nombre_chat}")',
                f'[aria-label*="{nombre_chat}"]',
                f'[title*="{nombre_chat}"]'
            ]
            
            for metodo in metodos_busqueda:
                try:
                    chat_elemento = contenedor.locator(estrategia['elementos']).locator(metodo)
                    if chat_elemento.count() > 0 and chat_elemento.is_visible():
                        print(f"[ENCONTRADO] Chat '{nombre_chat}' encontrado con método: {metodo}")
                        chat_elemento.click()
                        time.sleep(2)
                        print(f"[OK] Clic realizado en chat '{nombre_chat}'")
                        return True
                except Exception as e:
                    print(f"[DEBUG] Método {metodo} falló: {e}")
                    continue
                    
        except Exception as e:
            print(f"[DEBUG] Estrategia {estrategia['nombre']} falló: {e}")
            continue
    
    # Si todas las estrategias fallan, intentar búsqueda más amplia
    try:
        print(f"[DEBUG] Último intento: búsqueda amplia")
        todos_botones = page.locator('div[role="button"]')
        count_total = todos_botones.count()
        print(f"[DEBUG] Revisando {count_total} botones en total...")
        
        for i in range(min(50, count_total)):  # Revisar máximo 50 elementos
            try:
                boton = todos_botones.nth(i)
                if boton.is_visible():
                    # Verificar aria-label
                    aria_label = boton.get_attribute("aria-label")
                    if aria_label and nombre_chat.lower() in aria_label.lower():
                        print(f"[ENCONTRADO] Chat encontrado en posición {i}: {aria_label[:100]}")
                        
                        # Filtrar elementos de navegación antes de hacer clic
                        elementos_navegacion = [
                            "actualizaciones", "estados", "llamadas", "comunidades",
                            "configuración", "menú", "buscar", "nuevo chat"
                        ]
                        
                        es_navegacion = any(nav in aria_label.lower() for nav in elementos_navegacion)
                        if es_navegacion:
                            print(f"[DEBUG] Elemento de navegación ignorado: {aria_label[:50]}")
                            continue
                        
                        try:
                            boton.click()
                            time.sleep(2)
                            print(f"[OK] Clic realizado en chat '{nombre_chat}' via aria-label")
                            return True
                        except Exception as click_error:
                            print(f"[DEBUG] Error al hacer clic: {click_error}")
                            # Intentar con force=True
                            try:
                                boton.click(force=True)
                                time.sleep(2)
                                print(f"[OK] Clic forzado realizado en chat '{nombre_chat}'")
                                return True
                            except Exception as force_error:
                                print(f"[DEBUG] Error con clic forzado: {force_error}")
                                continue
                    
                    # Verificar texto interno
                    texto = boton.inner_text()
                    if texto and nombre_chat.lower() in texto.lower():
                        print(f"[ENCONTRADO] Chat encontrado por texto en posición {i}: {texto[:50]}")
                        try:
                            boton.click()
                            time.sleep(2)
                            print(f"[OK] Clic realizado en chat '{nombre_chat}' via texto")
                            return True
                        except Exception as click_error:
                            print(f"[DEBUG] Error al hacer clic: {click_error}")
                            # Intentar con force=True
                            try:
                                boton.click(force=True)
                                time.sleep(2)
                                print(f"[OK] Clic forzado realizado en chat '{nombre_chat}'")
                                return True
                            except Exception as force_error:
                                print(f"[DEBUG] Error con clic forzado: {force_error}")
                                continue
                        
            except Exception as e:
                continue
                
    except Exception as e:
        print(f"[DEBUG] Búsqueda amplia falló: {e}")
    
    # Si todos los intentos fallan
    print(f"[ERROR] No se pudo encontrar el chat '{nombre_chat}' con ninguna estrategia")
    return False
