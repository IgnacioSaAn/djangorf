import yagmail
import logging
from dotenv import load_dotenv
import os
load_dotenv()
logger = logging.getLogger(__name__)

_yagmail_client=None

def get_yagmail_client():
    """Obtiene o crea el cliente de yagmail de forma lazy."""
    global _yagmail_client
    
    if _yagmail_client is not None:
        logger.info("Cliente de yagmail ya inicializado")
        return _yagmail_client
    
    email = os.getenv('SMTP_EMAIL')
    password = os.getenv('SMTP_KEY')
    if not email:
        logger.error("SMTP_EMAIL no está configurado")
        return None
    if not password:
        logger.error("SMTP_KEY no está configurado")
        return None
    
    if not email or not password:
        logger.error("SMTP_EMAIL o SMTP_KEY no están configurados")
        return None
    
    try:
        _yagmail_client = yagmail.SMTP(email, password)

        return _yagmail_client
    except Exception as e:

        logger.error(f"Error al inicializar yagmail: {e}")
        return None

def send_email(subject, body, to):
    """Envía un email usando yagmail."""
    client = get_yagmail_client()
    if client is None:
        logger.error("No se puede enviar el email porque no se ha podido inicializar el cliente de yagmail.")
        return False
    
    try:
        client.send(to, subject, body)
        return True
    except Exception as e:
        logger.error(f"Error al enviar el email: {e}")
        return False