from playwright.sync_api import sync_playwright
import time
from .search import buscar_chat
from .search_bar import buscar_por_barra
from .waiter import wait_for_message
from .responder import enviar_respuesta

class WhatsAppBot:
    """
    Bot automatizado para WhatsApp Web usando Playwright.
    
    Funcionalidades:
    - Login automático vía QR
    - Búsqueda de chats (visible y por barra de búsqueda)
    - Espera de mensajes específicos
    - Respuesta automática
    """
    
    def __init__(self, headless=False, timeout=60000):
        """
        Inicializa el bot de WhatsApp.
        
        Args:
            headless: Si True, ejecuta sin interfaz gráfica
            timeout: Timeout en milisegundos para operaciones
        """
        self.headless = headless
        self.timeout = timeout
        self.playwright = None
        self.browser = None
        self.page = None
        self.is_logged_in = False
        
    def __enter__(self):
        """Context manager entry"""
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - limpia recursos"""
        self.close()
    
    def iniciar(self):
        """
        Inicia el navegador y va a WhatsApp Web.
        
        Returns:
            bool: True si se inicia correctamente
        """
        try:
            print("[INICIANDO] Abriendo navegador...")
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=self.headless)
            self.page = self.browser.new_page()
            self.page.goto("https://web.whatsapp.com/")
            print("[OK] Navegador iniciado y WhatsApp Web cargado")
            return True
        except Exception as e:
            print(f"[ERROR] No se pudo iniciar el navegador: {e}")
            return False
    
    def login(self):
        """
        Realiza el login escaneando el código QR.
        
        Returns:
            bool: True si el login es exitoso
        """
        try:
            print("[LOGIN] Esperando que escanees el QR...")
            self.page.wait_for_selector("canvas[aria-label*='Scan']", state="detached", timeout=self.timeout)
            print("[OK] QR escaneado, sesión iniciada")
            
            # Cerrar popup si aparece
            self._cerrar_popup_nuevo_aspecto()
            
            # Esperar a que WhatsApp Web cargue completamente
            print("[CARGANDO] Esperando que WhatsApp Web termine de cargar...")
            
            # Esperar múltiples indicadores de que está listo
            indicadores_carga = [
                '[data-testid="chat-list"]',
                '[data-testid="conversations-list"]', 
                'div[role="application"]',
                '[data-animate-chat-list]'
            ]
            
            elemento_encontrado = False
            for indicador in indicadores_carga:
                try:
                    self.page.wait_for_selector(indicador, state="visible", timeout=10000)
                    print(f"[DEBUG] Indicador encontrado: {indicador}")
                    elemento_encontrado = True
                    break
                except:
                    continue
            
            # Si no encuentra un indicador específico, intentar con selectores más generales
            if not elemento_encontrado:
                print("[DEBUG] Probando selectores alternativos...")
                selectores_alternativos = [
                    'div[data-testid]',  # Cualquier elemento con data-testid
                    'div[role="button"]',  # Botones (chats)
                    'div[aria-label]'  # Elementos con aria-label
                ]
                
                for selector in selectores_alternativos:
                    try:
                        elementos = self.page.locator(selector)
                        if elementos.count() > 0:
                            print(f"[DEBUG] Elementos encontrados con selector alternativo: {selector} ({elementos.count()} elementos)")
                            elemento_encontrado = True
                            break
                    except:
                        continue
            
            # Esperar tiempo adicional para estabilizar
            time.sleep(5)
            print("[OK] WhatsApp Web completamente cargado")
            
            self.is_logged_in = True
            return True
            
        except Exception as e:
            print(f"[ERROR] Error en login: {e}")
            return False
    
    def _cerrar_popup_nuevo_aspecto(self):
        """Cierra el popup de 'Continuar' si aparece con múltiples estrategias."""
        print("[VERIFICANDO] Buscando y cerrando popups...")
        
        # Lista de selectores para encontrar el botón "Continuar"
        selectores_continuar = [
            "button:has-text('Continuar')",
            "button:has-text('Continue')", 
            "div[role='button']:has-text('Continuar')",
            "div[role='button']:has-text('Continue')",
            "[data-testid*='continue']",
            "[data-testid*='continue-button']",
            "button[type='button']:has-text('Continuar')",
            "button[type='button']:has-text('Continue')",
            # Selectores más específicos para el popup de nuevo aspecto
            "div[data-animate-modal-popup] button:has-text('Continuar')",
            "div[data-animate-modal-popup] button:has-text('Continue')",
            # Selectores adicionales para variaciones del popup
            "button:text('Continuar')",
            "button:text('Continue')",
            "span:text('Continuar')",
            "span:text('Continue')"
        ]
        
        # Aumentar el tiempo de espera a 45 segundos (el popup puede tardar hasta 30-40 segundos)
        for intento in range(45):  # Intentar por 45 segundos
            try:
                print(f"[DEBUG] Intento {intento + 1}/45 - Buscando popup...")
                
                # Verificar si hay algún popup visible
                popup_detectado = False
                for selector in selectores_continuar:
                    try:
                        boton = self.page.locator(selector)
                        if boton.count() > 0 and boton.is_visible():
                            print(f"[DETECTADO] Popup encontrado con selector: {selector}")
                            # Intentar clic normal primero
                            try:
                                boton.click()
                                print("[OK] Clic en 'Continuar' ejecutado")
                            except Exception as e:
                                # Si falla, intentar clic forzado
                                print(f"[DEBUG] Clic normal falló: {e}, intentando clic forzado...")
                                boton.click(force=True)
                                print("[OK] Clic forzado en 'Continuar' ejecutado")
                            
                            popup_detectado = True
                            time.sleep(3)  # Esperar más tiempo a que se cierre
                            break
                    except Exception as e:
                        print(f"[DEBUG] Selector {selector} falló: {e}")
                        continue
                
                # Si se detectó y cerró un popup, verificar si desapareció
                if popup_detectado:
                    print("[VERIFICANDO] Confirmando que el popup se cerró...")
                    popup_sigue_presente = False
                    for selector in selectores_continuar:
                        try:
                            if self.page.locator(selector).is_visible():
                                popup_sigue_presente = True
                                break
                        except:
                            continue
                    
                    if not popup_sigue_presente:
                        print("[OK] Popup cerrado exitosamente")
                        break
                    else:
                        print("[WARNING] Popup aún presente, reintentando...")
                
                # Si no hay popup visible, verificar si ya estamos en la interfaz principal
                try:
                    # Buscar elementos que indiquen que WhatsApp Web está completamente cargado
                    elementos_principales = [
                        '[data-testid="chat-list"]',
                        '[data-testid="conversations-list"]',
                        'div[role="application"]',
                        'div[data-animate-chat-list]'
                    ]
                    
                    interfaz_lista = False
                    for elemento in elementos_principales:
                        if self.page.locator(elemento).is_visible():
                            interfaz_lista = True
                            break
                    
                    if interfaz_lista and not popup_detectado:
                        print("[OK] WhatsApp Web completamente cargado, no hay popups")
                        break
                        
                except Exception as e:
                    print(f"[DEBUG] Error verificando interfaz principal: {e}")
                
            except Exception as e:
                print(f"[DEBUG] Error en intento {intento + 1}: {e}")
            
            time.sleep(1)
        
        print("[COMPLETADO] Verificación de popups finalizada")
    
    def buscar_chat(self, nombre_chat, usar_barra_busqueda=False):
        """
        Busca y abre un chat específico.
        Intenta automáticamente ambos métodos si es necesario.
        
        Args:
            nombre_chat: Nombre del chat a buscar
            usar_barra_busqueda: Si True, usa la barra de búsqueda primero
        
        Returns:
            bool: True si encuentra el chat
        """
        if not self.is_logged_in:
            print("[ERROR] Debes hacer login primero")
            return False
        
        print(f"[BUSCANDO] Chat: '{nombre_chat}'")
        
        # Estrategia inteligente: intentar ambos métodos
        if usar_barra_busqueda:
            # Intentar primero por barra de búsqueda
            print("[ESTRATEGIA] Intentando búsqueda por barra...")
            if buscar_por_barra(self.page, nombre_chat):
                return True
            
            # Si falla, intentar búsqueda normal
            print("[ESTRATEGIA] Búsqueda por barra falló, intentando búsqueda normal...")
            return buscar_chat(self.page, nombre_chat)
        else:
            # Intentar primero búsqueda normal
            print("[ESTRATEGIA] Intentando búsqueda normal...")
            if buscar_chat(self.page, nombre_chat):
                return True
            
            # Si falla, intentar por barra de búsqueda
            print("[ESTRATEGIA] Búsqueda normal falló, intentando por barra...")
            return buscar_por_barra(self.page, nombre_chat)
    
    def esperar_mensaje(self, texto_esperado="hola", timeout_segundos=300):
        """
        Espera a que llegue un mensaje específico.
        
        Args:
            texto_esperado: Texto que debe contener el mensaje
            timeout_segundos: Tiempo máximo de espera en segundos
        
        Returns:
            bool: True si encuentra el mensaje
        """
        if not self.is_logged_in:
            print("[ERROR] Debes hacer login primero")
            return False
        
        return wait_for_message(self.page, texto_esperado, timeout_segundos * 1000)
    
    def enviar_mensaje(self, texto):
        """
        Envía un mensaje al chat activo.
        
        Args:
            texto: Texto del mensaje a enviar
        
        Returns:
            bool: True si se envía correctamente
        """
        if not self.is_logged_in:
            print("[ERROR] Debes hacer login primero")
            return False
        
        return enviar_respuesta(self.page, texto)
    
    def flujo_automatico(self, nombre_chat, mensaje_esperar="hola", respuesta="hola", usar_busqueda=False):
        """
        Ejecuta un flujo completo automatizado:
        1. Busca el chat
        2. Espera el mensaje específico
        3. Responde automáticamente
        
        Args:
            nombre_chat: Nombre del chat a abrir
            mensaje_esperar: Mensaje a esperar
            respuesta: Respuesta a enviar
            usar_busqueda: Si usar barra de búsqueda
        
        Returns:
            bool: True si el flujo se completa exitosamente
        """
        # 1. Buscar chat
        if not self.buscar_chat(nombre_chat, usar_busqueda):
            print(f"[ERROR] No se pudo abrir el chat '{nombre_chat}'")
            return False
        print(f"[OK] Chat '{nombre_chat}' abierto")
        
        # 2. Esperar mensaje
        print(f"[ESPERANDO] Mensaje que contenga: '{mensaje_esperar}'")
        if not self.esperar_mensaje(mensaje_esperar):
            print("[TIMEOUT] No se recibió el mensaje esperado")
            return False
        print(f"[OK] Mensaje '{mensaje_esperar}' recibido!")
        
        # 3. Enviar respuesta
        print(f"[RESPONDIENDO] Enviando: '{respuesta}'")
        if not self.enviar_mensaje(respuesta):
            print("[ERROR] No se pudo enviar la respuesta")
            return False
        print("[OK] Respuesta enviada correctamente")
        
        return True
    
    def close(self):
        """Cierra el navegador y limpia recursos."""
        try:
            if self.browser:
                print("[CERRANDO] Navegador...")
                self.browser.close()
            if self.playwright:
                self.playwright.stop()
            print("[OK] Recursos liberados")
        except Exception as e:
            print(f"[WARNING] Error al cerrar: {e}")
