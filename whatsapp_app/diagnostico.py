from playwright.sync_api import sync_playwright
import time

def esperar_qr(page):
    print("Esperando que escanees el QR...")
    page.wait_for_selector("canvas[aria-label='Escanee el código QR']", state="detached")
    print("QR escaneado, sesión iniciada.")

def listar_inputs(page):
    print("\nListando todos los elementos contenteditable visibles:\n")
    inputs = page.locator("div[contenteditable='true']")
    count = inputs.count()
    for i in range(count):
        el = inputs.nth(i)
        if el.is_visible():
            try:
                aria_label = el.get_attribute("aria-label") or ""
                placeholder = el.get_attribute("aria-placeholder") or ""
                print(f"[{i}] aria-label: '{aria_label}' | placeholder: '{placeholder}'")
            except:
                pass

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://web.whatsapp.com/")

        esperar_qr(page)
        time.sleep(2)
        listar_inputs(page)

        print("\nFin del diagnóstico.")
        browser.close()

if __name__ == "__main__":
    main()
