from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://web.whatsapp.com/")
        print("Esperando que escanees el QR...")
        page.wait_for_selector("canvas[aria-label*='QR']", state="detached")
        print("QR escaneado, sesión iniciada.\n")

        # Listar cualquier campo que sea contenteditable
        elementos = page.locator("[contenteditable='true']")
        total = elementos.count()
        print(f"Detectados {total} elementos contenteditable en la página:\n")
        for i in range(total):
            try:
                el = elementos.nth(i)
                html = el.evaluate("el => el.outerHTML")
                print(f"[{i}] {html[:200]}...\n")
            except:
                pass

        print("\nBusca arriba el que parezca tu cuadro de búsqueda.")
        input("Presiona Enter para cerrar...")
        browser.close()

if __name__ == "__main__":
    main()
