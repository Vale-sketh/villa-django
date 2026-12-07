import json
import logging
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.conf import settings


logger = logging.getLogger(__name__)


class WhatsAppNotConfigured(Exception):
    pass


class WhatsAppSendError(Exception):
    pass


def enviar_boleto_por_whatsapp(*, telefono, folio, nombre, comentario, fecha, sitio):
    config = (
        settings.WHATSAPP_ACCESS_TOKEN,
        settings.WHATSAPP_PHONE_NUMBER_ID,
        settings.WHATSAPP_TEMPLATE_NAME,
        settings.WHATSAPP_GRAPH_API_VERSION,
    )
    if not all(config):
        raise WhatsAppNotConfigured

    parametros = [
        str(folio),
        nombre,
        (comentario.strip() or 'Comentario enviado')[:900],
        fecha,
        sitio,
    ]
    payload = {
        'messaging_product': 'whatsapp',
        'to': telefono,
        'type': 'template',
        'template': {
            'name': settings.WHATSAPP_TEMPLATE_NAME,
            'language': {'code': settings.WHATSAPP_TEMPLATE_LANGUAGE},
            'components': [{
                'type': 'body',
                'parameters': [
                    {'type': 'text', 'text': valor}
                    for valor in parametros
                ],
            }],
        },
    }
    url = (
        f"https://graph.facebook.com/"
        f"{settings.WHATSAPP_GRAPH_API_VERSION}/"
        f"{settings.WHATSAPP_PHONE_NUMBER_ID}/messages"
    )
    request = Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'Authorization': f'Bearer {settings.WHATSAPP_ACCESS_TOKEN}',
            'Content-Type': 'application/json',
        },
        method='POST',
    )

    try:
        with urlopen(request, timeout=15) as response:
            if not 200 <= response.status < 300:
                raise WhatsAppSendError
    except HTTPError as error:
        logger.warning('WhatsApp Cloud API rejected ticket delivery (HTTP %s)', error.code)
        raise WhatsAppSendError from error
    except (URLError, TimeoutError) as error:
        logger.warning('WhatsApp Cloud API is unavailable')
        raise WhatsAppSendError from error
