# 🤖 sine_ui_lib

**Librería Python para automatizar WhatsApp Web con Playwright**

Una librería moderna y robusta que permite automatizar WhatsApp Web para leer mensajes y responder automáticamente. Ideal para bots de atención al cliente, respuestas automáticas y automatización de mensajería.

## 🚀 Características

- ✅ **Login automático** vía código QR
- ✅ **Búsqueda de chats** (visibles y por barra de búsqueda)
- ✅ **Espera de mensajes específicos** con timeout configurable
- ✅ **Respuesta automática** inteligente
- ✅ **API orientada a objetos** fácil de usar
- ✅ **Manejo robusto de errores** y timeouts
- ✅ **Soporte multiplataforma** (Windows, macOS, Linux)
- ✅ **Compatible con Python 3.8+**

## 📦 Instalación

### Opción 1: Desde GitHub (Recomendado)

```bash
pip install git+https://github.com/DiegoCross7/sine_ui_lib.git
```

### Opción 2: Versión específica

```bash
pip install git+https://github.com/DiegoCross7/sine_ui_lib.git@v0.1.3
```

### Opción 3: Con PDM (Para desarrollo)

```bash
pdm add git+https://github.com/DiegoCross7/sine_ui_lib.git
```

### 🔧 Configuración inicial

Después de instalar, debes instalar los navegadores de Playwright:

```bash
playwright install
```

## 🎯 Uso rápido

### Ejemplo básico con clase (Recomendado)

```python
from sine_ui_lib import WhatsAppBot

# Crear y usar el bot
with WhatsAppBot() as bot:
    # Iniciar navegador
    bot.iniciar()

    # Login (escanear QR)
    bot.login()

    # Flujo automático: buscar chat → esperar "hola" → responder "hola"
    bot.flujo_automatico(
        nombre_chat="Juan",
        mensaje_esperar="hola",
        respuesta="¡Hola! ¿En qué puedo ayudarte?"
    )
```

### Ejemplo con control manual

```python
from sine_ui_lib import WhatsAppBot

with WhatsAppBot() as bot:
    bot.iniciar()
    bot.login()

    # Buscar chat específico
    if bot.buscar_chat("Cliente"):
        print("Chat encontrado")

        # Esperar mensaje específico (máximo 5 minutos)
        if bot.esperar_mensaje("cotización", timeout_segundos=300):
            print("Mensaje de cotización recibido")

            # Enviar respuesta personalizada
            bot.enviar_mensaje("Te envío la cotización enseguida...")
```

### Búsqueda avanzada por barra

```python
# Para chats que no están visibles en la lista principal
with WhatsAppBot() as bot:
    bot.iniciar()
    bot.login()

    # Usar barra de búsqueda para encontrar contactos
    bot.buscar_chat("Contacto Lejano", usar_barra_busqueda=True)
```

## 📚 API Completa

### Clase `WhatsAppBot`

#### Constructor

```python
WhatsAppBot(headless=False, timeout=60000)
```

- `headless`: Ejecutar sin interfaz gráfica (False por defecto)
- `timeout`: Timeout en milisegundos para operaciones (60 segundos por defecto)

#### Métodos principales

##### `iniciar() -> bool`

Inicia el navegador y carga WhatsApp Web.

##### `login() -> bool`

Realiza login escaneando el código QR.

##### `buscar_chat(nombre_chat: str, usar_barra_busqueda: bool = False) -> bool`

Busca y abre un chat específico.

- `nombre_chat`: Nombre del contacto o grupo
- `usar_barra_busqueda`: Si True, usa la barra de búsqueda para contactos no visibles

##### `esperar_mensaje(texto_esperado: str = "hola", timeout_segundos: int = 300) -> bool`

Espera a que llegue un mensaje que contenga el texto especificado.

##### `enviar_mensaje(texto: str) -> bool`

Envía un mensaje al chat activo.

##### `flujo_automatico(nombre_chat, mensaje_esperar, respuesta, usar_busqueda=False) -> bool`

Ejecuta un flujo completo automatizado.

### Funciones individuales

También puedes usar las funciones por separado para mayor control:

```python
from sine_ui_lib import buscar_chat, wait_for_message, enviar_respuesta, buscar_por_barra
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://web.whatsapp.com/")

    # Usar funciones individuales
    buscar_chat(page, "Contacto")
    wait_for_message(page, "hola", timeout=300000)
    enviar_respuesta(page, "¡Hola!")

    browser.close()
```

## 🔧 Configuración avanzada

### Con PDM (Gestión de dependencias)

```toml
# pyproject.toml
[project]
dependencies = [
    "sine_ui_lib @ git+https://github.com/DiegoCross7/sine_ui_lib.git",
    "playwright>=1.54.0"
]
```

## 🛠️ Desarrollo

### Instalación para desarrollo

```bash
git clone https://github.com/DiegoCross7/sine_ui_lib.git
cd sine_ui_lib
pdm install
```

### Estructura del proyecto

```
sine_ui_lib/
├── src/sine_ui_lib/
│   ├── __init__.py      # Exportaciones principales
│   ├── bot.py           # Clase WhatsAppBot
│   ├── search.py        # Búsqueda en lista visible
│   ├── search_bar.py    # Búsqueda por barra
│   ├── waiter.py        # Espera de mensajes
│   ├── responder.py     # Envío de respuestas
│   ├── reader.py        # Lectura de mensajes
│   └── login.py         # Funciones de login
├── pyproject.toml       # Configuración PDM
└── README.md           # Este archivo
```

## 🚨 Limitaciones y consideraciones

- **Uso responsable**: Esta librería debe usarse respetando los términos de servicio de WhatsApp
- **Rate limiting**: WhatsApp puede detectar uso automatizado excesivo
- **Dependencia de UI**: Basado en selectores DOM que pueden cambiar
- **Conexión requerida**: Necesita conexión a internet estable
- **Sesión única**: Solo una sesión de WhatsApp Web por navegador

## 🔍 Solución de problemas

### Error: "strict mode violation"

```python
# Usar búsqueda por barra si hay múltiples elementos
bot.buscar_chat("Contacto", usar_barra_busqueda=True)
```

### Timeout al esperar mensajes

```python
# Aumentar timeout
bot.esperar_mensaje("hola", timeout_segundos=600)  # 10 minutos
```

### Selectores no encontrados

```python
# Verificar que WhatsApp Web esté cargado completamente
time.sleep(5)  # Esperar después del login
```

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📄 Licencia

MIT License - ver archivo `LICENSE` para más detalles.

## 🆘 Soporte

- **Issues**: [GitHub Issues](https://github.com/DiegoCross7/sine_ui_lib/issues)
- **Documentación**: [Wiki del proyecto](https://github.com/DiegoCross7/sine_ui_lib/wiki)
- **Email**: diegogabrielcentenofalcon7@gmail.com

---

⭐ **¡Si te resulta útil, no olvides dar una estrella al repositorio!**

## Instalación

```bash
pdm add git+https://github.com/DiegoCross7/sine_ui_lib.git@v0.1.0
pdm run playwright install
```
