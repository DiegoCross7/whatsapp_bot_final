# sine_ui_lib - Librería para automatizar WhatsApp Web con Playwright

from .search import buscar_chat
from .search_bar import buscar_por_barra
from .waiter import wait_for_message
from .responder import enviar_respuesta
from .bot import WhatsAppBot
from .reader import *
from .login import *

__version__ = "0.1.3"
__all__ = [
    "WhatsAppBot",      # Clase principal
    "buscar_chat",      # Búsqueda en lista visible
    "buscar_por_barra", # Búsqueda por barra
    "wait_for_message", # Esperar mensajes
    "enviar_respuesta"  # Enviar respuestas
]