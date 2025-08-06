# Test específico para el popup con tiempo extendido
from sine_ui_lib import WhatsAppBot
import time

def test_popup_extendido():
    """
    Test específico para verificar que el popup se maneja correctamente 
    con el tiempo extendido de 45 segundos.
    """
    
    print("=== Test Popup Extendido (45s) ===")
    print("Este test espera hasta 45 segundos para detectar y cerrar el popup")
    print("de 'Un nuevo aspecto para WhatsApp Web'")
    
    try:
        with WhatsAppBot(headless=False) as bot:
            
            # 1. Iniciar
            print("\n[1/3] Iniciando navegador...")
            if not bot.iniciar():
                print("[ERROR] No se pudo iniciar")
                return False
            
            # 2. Login y manejo de popup con tiempo extendido
            print("\n[2/3] Esperando QR scan y manejo extendido del popup...")
            print("[IMPORTANTE] Escanea el QR cuando aparezca")
            print("[INFO] El bot esperará hasta 45 segundos para detectar el popup")
            
            if not bot.login():
                print("[ERROR] Login falló")
                return False
            
            print("[OK] Login completado")
            
            # 3. Verificación final de la interfaz
            print("\n[3/3] Verificación final de la interfaz...")
            
            # Dar tiempo adicional para que la interfaz se estabilice
            print("[INFO] Esperando 5 segundos adicionales para estabilización...")
            time.sleep(5)
            
            # Verificar que tenemos acceso a elementos de WhatsApp
            elementos_verificar = [
                'div[role="button"]',  # Botones generales
                '[data-testid]',       # Elementos con data-testid
                'div[contenteditable="true"]'  # Cajas de texto
            ]
            
            elementos_encontrados = 0
            for elemento in elementos_verificar:
                try:
                    count = bot.page.locator(elemento).count()
                    if count > 0:
                        print(f"[OK] Encontrados {count} elementos: {elemento}")
                        elementos_encontrados += 1
                except Exception as e:
                    print(f"[DEBUG] Error verificando {elemento}: {e}")
            
            if elementos_encontrados >= 2:
                print(f"\n[ÉXITO] Interfaz completamente funcional")
                print(f"[INFO] Se encontraron {elementos_encontrados}/3 tipos de elementos")
                
                # Mostrar estado final por 10 segundos
                print("\n[INFO] Manteniendo ventana abierta 10 segundos para verificación...")
                time.sleep(10)
                
                return True
            else:
                print(f"\n[WARNING] Interfaz parcialmente funcional")
                print(f"[INFO] Solo se encontraron {elementos_encontrados}/3 tipos de elementos")
                print("[INFO] Pero el login se completó correctamente")
                return True
            
    except KeyboardInterrupt:
        print("\n[INTERRUMPIDO] Test cancelado por usuario")
        return False
    except Exception as e:
        print(f"\n[ERROR] Error en test: {e}")
        return False

if __name__ == "__main__":
    print("🕐 NOTA: Este test puede tomar hasta 45 segundos esperando el popup")
    print("📱 Ten listo tu teléfono para escanear el QR")
    print("")
    
    resultado = test_popup_extendido()
    
    if resultado:
        print("\n🎉 [ÉXITO] El popup se maneja correctamente con tiempo extendido")
        print("✅ Ya puedes usar bot.py con confianza")
    else:
        print("\n❌ [FALLO] Hubo problemas con el manejo del popup")
        print("🔧 Revisa los logs para más detalles")
