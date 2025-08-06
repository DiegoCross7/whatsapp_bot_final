# 🤖 WhatsApp Bot Automatizado

Bot profesional para automatización de WhatsApp Web desarrollado con Python y Playwright.

## ✨ Características

- 🔄 **Automatización completa** de WhatsApp Web
- 📱 **Login automático** via código QR
- 🎯 **Detección inteligente** de mensajes específicos
- 💬 **Respuestas automáticas** configurables
- 🛡️ **Manejo robusto** de popups y errores
- 📦 **Librería modular** bien estructurada
- 🔍 **Búsqueda avanzada** de chats

## 🚀 Instalación y Uso

### Requisitos

- Python 3.11+
- PDM (Python Dependency Manager)

### Instalación

```bash
# Clonar el repositorio
git clone https://github.com/DiegoCross7/whatsapp_bot_final.git
cd whatsapp_bot_final

# Instalar dependencias
pdm install

# Ejecutar el bot
pdm run python bot.py
```

### Configuración

Edita el archivo `bot.py` para personalizar:

```python
CHAT_NAME = "LIZ"              # Nombre del chat a monitorear
MENSAJE_ESPERAR = "hola"       # Palabra clave que activará la respuesta
RESPUESTA = "hola"             # Respuesta automática
USAR_BUSQUEDA = True           # Usar barra de búsqueda para encontrar chats
```

## 🏗️ Arquitectura

El proyecto está organizado en una librería modular (`sine_ui_lib`) con:

```
whatsapp_bot_final/
├── bot.py                    # Script principal
├── sine_ui_lib/             # Librería principal
│   └── src/sine_ui_lib/
│       ├── bot.py           # Clase principal WhatsAppBot
│       ├── login.py         # Manejo de autenticación QR
│       ├── search_bar.py    # Búsqueda avanzada de chats
│       ├── waiter.py        # Detección de mensajes
│       └── responder.py     # Envío de respuestas
├── debug_chat.py            # Herramientas de debug
└── pyproject.toml          # Configuración del proyecto
```

## 🎯 Funcionalidades Principales

### 1. Login Automático
- Detección automática del código QR
- Manejo inteligente de popups de WhatsApp
- Verificación de carga completa

### 2. Búsqueda de Chats
- Búsqueda por barra de búsqueda
- Fallback a búsqueda en lista principal
- Múltiples estrategias de localización

### 3. Detección de Mensajes
- Monitoreo en tiempo real
- Filtrado por palabras clave
- Detección de mensajes nuevos

### 4. Respuestas Automáticas
- Envío automático de respuestas
- Verificación de entrega
- Manejo robusto de errores

## 🛠️ Herramientas de Debug

```bash
# Debug de apertura de chats
pdm run python debug_chat.py

# Test de componentes individuales
pdm run python -c "from sine_ui_lib import buscar_chat; print('Librería cargada correctamente')"
```

## 📦 Tecnologías Utilizadas

- **Python 3.13** - Lenguaje principal
- **Playwright** - Automatización de navegador
- **PDM** - Gestión de dependencias
- **WhatsApp Web** - Plataforma objetivo

## 🎯 Casos de Uso

- ✅ Respuestas automáticas a clientes
- ✅ Monitoreo de mensajes específicos
- ✅ Automatización de tareas repetitivas
- ✅ Integración con sistemas empresariales

## 🔧 Personalización

### Cambiar Chat de Destino
```python
CHAT_NAME = "Tu Chat Aquí"
```

### Múltiples Palabras Clave
```python
# Modificar en waiter.py
if any(palabra in mensaje.lower() for palabra in ["hola", "hello", "hi"]):
```

### Respuestas Dinámicas
```python
# Modificar en responder.py para respuestas más complejas
respuestas = {
    "hola": "¡Hola! ¿En qué puedo ayudarte?",
    "precio": "Nuestros precios son...",
    "horario": "Atendemos de 9 AM a 6 PM"
}
```

## 🐛 Troubleshooting

### El bot no encuentra el chat
- Verificar que el chat existe en WhatsApp Web
- Usar `debug_chat.py` para diagnosis
- Comprobar configuración de búsqueda

### Problemas con popups
- El bot maneja automáticamente popups comunes
- Timeout configurado para 45 segundos
- Verificar conexión a internet

### Errores de Playwright
```bash
# Reinstalar navegadores
pdm run playwright install chromium
```

## 📝 Licencia

Este proyecto está desarrollado para fines educativos y de demostración técnica.

## 👨‍💻 Desarrollador

Desarrollado por DiegoCross7 como demostración de automatización avanzada con Python.

---

⭐ **¡Dale una estrella al repo si te resultó útil!**
