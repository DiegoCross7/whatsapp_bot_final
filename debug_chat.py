# Debug específico para entender por qué el chat no se abre
from sine_ui_lib import WhatsAppBot
import time

def debug_chat_opening():
    """
    Debug para entender por qué el chat no se abre correctamente
    """
    
    print("=== Debug Apertura de Chat ===")
    
    try:
        with WhatsAppBot(headless=False) as bot:
            
            # 1. Iniciar y login
            print("\n[1] Iniciando y login...")
            if not bot.iniciar() or not bot.login():
                return False
            
            # 2. Tomar screenshot del estado inicial
            print("\n[2] Estado después del login...")
            try:
                bot.page.screenshot(path="debug_after_login.png")
                print("[DEBUG] Screenshot guardado: debug_after_login.png")
            except:
                pass
            
            # 3. Ver qué elementos están disponibles
            print("\n[3] Elementos disponibles en la página...")
            try:
                # Contar elementos importantes
                botones = bot.page.locator('div[role="button"]').count()
                textboxes = bot.page.locator('div[contenteditable="true"]').count()
                data_testids = bot.page.locator('[data-testid]').count()
                
                print(f"[DEBUG] Botones disponibles: {botones}")
                print(f"[DEBUG] Cajas de texto: {textboxes}")
                print(f"[DEBUG] Elementos con data-testid: {data_testids}")
                
                # Buscar específicamente elementos de WhatsApp
                whatsapp_elements = [
                    '[data-testid="chat-list"]',
                    '[data-testid="conversations-list"]',
                    'div[data-animate-chat-list]',
                    '[data-testid="search-button"]',
                    'div[contenteditable="true"][data-tab="3"]'
                ]
                
                for element in whatsapp_elements:
                    try:
                        count = bot.page.locator(element).count()
                        is_visible = bot.page.locator(element).is_visible() if count > 0 else False
                        print(f"[DEBUG] {element}: {count} elementos, visible: {is_visible}")
                    except Exception as e:
                        print(f"[DEBUG] Error con {element}: {e}")
                        
            except Exception as e:
                print(f"[DEBUG] Error contando elementos: {e}")
            
            # 4. Intentar buscar el chat paso a paso con más debug
            print("\n[4] Intentando búsqueda paso a paso...")
            
            # Paso 4a: Buscar barra de búsqueda
            search_box = None
            search_selectors = [
                'div[contenteditable="true"][data-tab="3"]',
                '[data-testid="chat-list-search"]',
                '[role="textbox"][placeholder*="Buscar"]'
            ]
            
            for selector in search_selectors:
                try:
                    element = bot.page.locator(selector)
                    if element.count() > 0:
                        print(f"[DEBUG] Barra de búsqueda encontrada: {selector}")
                        search_box = element
                        break
                except Exception as e:
                    print(f"[DEBUG] Error con selector {selector}: {e}")
            
            if not search_box:
                print("[ERROR] No se encontró barra de búsqueda")
                return False
            
            # Paso 4b: Hacer clic en la barra de búsqueda
            print("\n[4b] Haciendo clic en barra de búsqueda...")
            try:
                search_box.click(force=True)
                time.sleep(1)
                print("[DEBUG] Clic en barra de búsqueda exitoso")
            except Exception as e:
                print(f"[ERROR] Error haciendo clic en barra: {e}")
                return False
            
            # Paso 4c: Escribir en la barra
            print("\n[4c] Escribiendo 'LIZ'...")
            try:
                search_box.fill("LIZ")
                time.sleep(2)
                print("[DEBUG] Texto escrito exitosamente")
            except Exception as e:
                print(f"[ERROR] Error escribiendo: {e}")
                return False
            
            # Paso 4d: Buscar resultados
            print("\n[4d] Buscando resultados...")
            result_selectors = [
                'div[role="grid"]',
                '[data-testid="search-results"]',
                'div[role="button"]:has-text("LIZ")'
            ]
            
            result_found = False
            for selector in result_selectors:
                try:
                    results = bot.page.locator(selector)
                    count = results.count()
                    print(f"[DEBUG] {selector}: {count} resultados")
                    
                    if count > 0:
                        # Buscar específicamente LIZ
                        liz_result = results.locator(':has-text("LIZ")').first
                        if liz_result.count() > 0 and liz_result.is_visible():
                            print("[DEBUG] Resultado LIZ encontrado, haciendo clic...")
                            liz_result.click(force=True)
                            result_found = True
                            time.sleep(3)
                            break
                            
                except Exception as e:
                    print(f"[DEBUG] Error con resultados {selector}: {e}")
            
            if not result_found:
                print("[ERROR] No se encontró resultado LIZ")
                return False
            
            # Paso 4e: Verificar que el chat se abrió
            print("\n[4e] Verificando apertura del chat...")
            try:
                bot.page.screenshot(path="debug_after_click.png")
                print("[DEBUG] Screenshot después del clic: debug_after_click.png")
            except:
                pass
            
            # Verificar elementos del chat
            chat_elements = [
                '[data-testid="conversation-header"]',
                '[data-testid="conversation-panel-messages"]',
                'div[contenteditable="true"][data-tab="10"]',
                '.selectable-text'
            ]
            
            chat_open = False
            for element in chat_elements:
                try:
                    count = bot.page.locator(element).count()
                    is_visible = bot.page.locator(element).is_visible() if count > 0 else False
                    print(f"[DEBUG] {element}: {count} elementos, visible: {is_visible}")
                    if count > 0 and is_visible:
                        chat_open = True
                except Exception as e:
                    print(f"[DEBUG] Error verificando {element}: {e}")
            
            if chat_open:
                print("\n🎉 [ÉXITO] Chat parece estar abierto")
                print("[INFO] Manteniendo abierto 15 segundos para verificación manual...")
                time.sleep(15)
                return True
            else:
                print("\n❌ [FALLO] Chat no parece estar abierto")
                print("[INFO] Manteniendo abierto 15 segundos para debug manual...")
                time.sleep(15)
                return False
            
    except Exception as e:
        print(f"\n[ERROR] Error general: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Este debug te ayudará a entender qué está pasando")
    print("📸 Se tomarán screenshots para análisis")
    print("")
    
    debug_chat_opening()
