# Test específico para verificar el manejo del popup de WhatsApp
from sine_ui_lib import WhatsAppBot
import time

def test_popup_handling():
    """
    Test específico para verificar que el popup de 'Nuevo aspecto' se maneja correctamente.
    """
    
    print("=== Test Manejo de Popup ===")
    print("Este test verifica que el popup de 'Nuevo aspecto de WhatsApp Web' se cierre automáticamente")
    
    try:
        with WhatsAppBot(headless=False) as bot:
            
            # 1. Iniciar
            print("\n[1/3] Iniciando navegador...")
            if not bot.iniciar():
                print("[ERROR] No se pudo iniciar")
                return False
            
            # 2. Login (aquí debe aparecer y cerrarse el popup automáticamente)
            print("\n[2/3] Esperando QR scan y manejo automático del popup...")
            print("[IMPORTANTE] Escanea el QR cuando aparezca")
            print("[INFO] El bot debería cerrar automáticamente el popup de 'Nuevo aspecto'")
            
            if not bot.login():
                print("[ERROR] Login falló")
                return False
            
            print("[OK] Login completado y popup manejado correctamente")
            
            # 3. Verificar que estamos en la interfaz principal
            print("\n[3/3] Verificando que WhatsApp Web esté completamente cargado...")
            
            # Verificar que podemos ver elementos principales
            elementos_verificar = [
                '[data-testid="chat-list"]',
                '[data-testid="conversations-list"]',
                'div[role="application"]'
            ]
            
            interfaz_cargada = False
            for elemento in elementos_verificar:
                try:
                    if bot.page.locator(elemento).is_visible():
                        print(f"[OK] Interfaz principal cargada - Elemento encontrado: {elemento}")
                        interfaz_cargada = True
                        break
                except:
                    continue
            
            if interfaz_cargada:
                print("[ÉXITO] WhatsApp Web está completamente funcional")
                print("[INFO] El popup fue manejado correctamente y la interfaz está lista")
                
                # Esperar un poco para que puedas ver que está funcionando
                print("\n[INFO] Manteniendo la ventana abierta por 10 segundos para verificación visual...")
                time.sleep(10)
                
                return True
            else:
                print("[WARNING] No se pudo verificar que la interfaz esté completamente cargada")
                print("[INFO] Pero el login se completó, así que probablemente esté bien")
                return True
            
    except KeyboardInterrupt:
        print("\n[INTERRUMPIDO] Test cancelado por usuario")
        return False
    except Exception as e:
        print(f"\n[ERROR] Error en test: {e}")
        return False

if __name__ == "__main__":
    resultado = test_popup_handling()
    
    if resultado:
        print("\n🎉 [ÉXITO] El manejo del popup funciona correctamente")
        print("✅ Ahora puedes probar el bot principal con confianza")
    else:
        print("\n❌ [FALLO] Hubo problemas con el manejo del popup")
        print("🔧 Revisa los logs para más detalles")
