# Versión ultra-debugging para verificar el problema
from sine_ui_lib import WhatsAppBot
import time

def debug_whatsapp():
    """
    Versión ultra-debugging para entender qué está pasando.
    """
    
    print("=== Ultra Debug WhatsApp ===")
    print("Este test va a hacer debugging exhaustivo")
    
    try:
        with WhatsAppBot(headless=False) as bot:
            
            # 1. Iniciar
            print("\n[1] Iniciando navegador...")
            if not bot.iniciar():
                print("[ERROR] No se pudo iniciar")
                return
            
            # 2. Login
            print("\n[2] Esperando QR scan...")
            if not bot.login():
                print("[ERROR] Login falló")
                return
            
            print("\n[3] Esperando 10 segundos adicionales para que cargue todo...")
            time.sleep(10)
            
            # 3. Debug exhaustivo de la página
            print("\n[4] DEBUGGING EXHAUSTIVO:")
            
            # A. Verificar título de la página
            try:
                titulo = bot.page.title()
                print(f"[INFO] Título de la página: {titulo}")
            except Exception as e:
                print(f"[ERROR] No se pudo obtener título: {e}")
            
            # B. Verificar URL actual
            try:
                url = bot.page.url
                print(f"[INFO] URL actual: {url}")
            except Exception as e:
                print(f"[ERROR] No se pudo obtener URL: {e}")
            
            # C. Buscar elementos principales de WhatsApp
            elementos_principales = [
                "div[data-testid='app']",
                "div[data-testid='chat-list']",
                "div[data-testid='conversations-list']",
                "div[role='application']",
                "div[data-animate-chat-list]",
                "div[role='button']"
            ]
            
            print("\n[5] Buscando elementos principales:")
            for elemento in elementos_principales:
                try:
                    locator = bot.page.locator(elemento)
                    count = locator.count()
                    if count > 0:
                        primer_elemento = locator.first
                        visible = primer_elemento.is_visible() if count > 0 else False
                        print(f"[ENCONTRADO] {elemento}: {count} elementos, primer visible: {visible}")
                    else:
                        print(f"[NO ENCONTRADO] {elemento}: 0 elementos")
                except Exception as e:
                    print(f"[ERROR] {elemento}: {e}")
            
            # D. Hacer screenshot para debug visual
            try:
                screenshot_path = "debug_whatsapp.png"
                bot.page.screenshot(path=screenshot_path)
                print(f"[SCREENSHOT] Guardado en: {screenshot_path}")
            except Exception as e:
                print(f"[ERROR] No se pudo tomar screenshot: {e}")
            
            # E. Obtener HTML de una parte específica para debug
            try:
                print("\n[6] Obteniendo HTML de la aplicación principal...")
                app_html = bot.page.locator("div").first.inner_html()
                # Buscar palabras clave de WhatsApp
                palabras_clave = ["chat", "message", "conversation", "whatsapp", "data-testid"]
                for palabra in palabras_clave:
                    if palabra.lower() in app_html.lower():
                        print(f"[ENCONTRADO] Palabra clave '{palabra}' en HTML")
                    else:
                        print(f"[NO ENCONTRADO] Palabra clave '{palabra}' en HTML")
            except Exception as e:
                print(f"[ERROR] No se pudo obtener HTML: {e}")
            
            # F. Intentar buscar cualquier texto que parezca un nombre de chat
            try:
                print("\n[7] Buscando posibles nombres de chats...")
                todos_elementos_texto = bot.page.locator("*").all()
                nombres_posibles = []
                
                for i, elemento in enumerate(todos_elementos_texto[:20]):  # Solo los primeros 20
                    try:
                        texto = elemento.inner_text()
                        if texto and len(texto.strip()) > 0 and len(texto) < 50:
                            if any(char.isalpha() for char in texto):  # Tiene letras
                                nombres_posibles.append(texto.strip())
                    except:
                        continue
                
                if nombres_posibles:
                    print(f"[INFO] Posibles textos/nombres encontrados:")
                    for i, nombre in enumerate(nombres_posibles[:10]):  # Mostrar solo 10
                        print(f"  {i+1}. {nombre}")
                else:
                    print("[WARNING] No se encontraron textos que parezcan nombres")
                    
            except Exception as e:
                print(f"[ERROR] Error buscando nombres: {e}")
            
            print("\n[8] Debug completo. Cerrando en 10 segundos...")
            time.sleep(10)
            
    except KeyboardInterrupt:
        print("\n[INTERRUMPIDO] Debug cancelado")
    except Exception as e:
        print(f"\n[ERROR] Error en debug: {e}")

if __name__ == "__main__":
    debug_whatsapp()
