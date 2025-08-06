from sine_ui_lib.login import login_qr
from sine_ui_lib.reader import leer_mensaje
from sine_ui_lib.responder import enviar_respuesta


import time

def main():
    page = login_qr()

    while True:
        msg = leer_mensaje(page)
        if msg and msg.lower() == "hola":
            print(f"📩 Mensaje recibido: {msg}")
            enviar_respuesta(page, "¡Hola! Soy un bot en pruebas.")
            break
        time.sleep(3)

if __name__ == "__main__":
    main()
