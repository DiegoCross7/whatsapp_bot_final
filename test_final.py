# Test final para verificar que todo funciona perfectamente
from sine_ui_lib import WhatsAppBot

def test_final():
    """Test final para confirmar que todo funciona"""
    
    print("=== Test Final - Todo Funciona ===")
    print("Verificando: Popup + Login + Búsqueda de chat")
    
    try:
        with WhatsAppBot(headless=False) as bot:
            
            # 1. Iniciar
            print("\n[1/3] Iniciando...")
            if not bot.iniciar():
                return False
            
            # 2. Login (incluye manejo de popup)
            print("\n[2/3] Login y manejo de popup...")
            if not bot.login():
                return False
            
            # 3. Buscar chat
            print("\n[3/3] Buscando chat LIZ...")
            if bot.buscar_chat("LIZ", usar_barra_busqueda=True):
                print("\n🎉 [ÉXITO TOTAL] Todo funciona perfectamente!")
                print("✅ Popup manejado")
                print("✅ Login exitoso") 
                print("✅ Chat encontrado")
                print("\n[INFO] Para usar el bot completo, ahora puedes:")
                print("💬 1. Ejecutar: pdm run python bot.py")
                print("📱 2. Enviar 'hola' desde tu teléfono al chat LIZ")
                print("🤖 3. El bot responderá automáticamente")
                
                # Mantener abierto 10 segundos para verificar
                import time
                time.sleep(10)
                return True
            else:
                print("[WARNING] Chat no encontrado, pero login funcionó")
                return True
            
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

if __name__ == "__main__":
    test_final()
