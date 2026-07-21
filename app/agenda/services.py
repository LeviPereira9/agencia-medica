import requests
from requests.exceptions import ConnectionError, Timeout, JSONDecodeError
import os
import logging
from .messages import ErrorMessages, AppointmentMessages

from app.models import Appointment;

logger = logging.getLogger(__name__)


def fetch(url:str):

    # Config correta 
    if not url:
        
        logger.error("URL da api não configurada. Verifique a variável de ambiente API_URL.")
        return None, ErrorMessages.URL_ERROR.value

    limit = 5

    try:
        response = requests.get(url, timeout=limit)

    except ConnectionError: #Erro de conexão

        logger.error(f"Erro de conexão ao acessar {url}")
        return None, ErrorMessages.CONNECTION_ERROR.value
    
    except Timeout: #Erro tempo de req

        logger.error(f"Timeout ao acessar {url} (limite: {limit}s)")
        return None, ErrorMessages.TIMEOUT_ERROR.value
    
    try: #Parsear
        data = response.json()
   
    except JSONDecodeError as e: #N recebemos json

        logger.error(f"Erro ao decodificar JSON de {url}: {e}")
            
        return None, ErrorMessages.JSON_DECODE_ERROR.value
    
    if response.status_code == 404: #Endpoint não encontrado
     
        logger.warning(f"GET {url} -> 404 Not Found")
        return None, ErrorMessages.HTTP_404.value
    
    if response.status_code == 500:#Erro no serv

        logger.error(f"GET {url} -> 500 Internal Server Error")
        return None, ErrorMessages.HTTP_500.value
    
    if response.status_code != 200: # Generics
        
        logger.error(f"GET {url} -> {response.status_code}")
        return None, ErrorMessages.HTTP_GENERIC(response.status_code)
    
    return data, None

def fetch_appointments():
    url = os.getenv("API_URL")

    data, error = fetch(url)

    if error: 
        return None, error
    
    if not isinstance(data, list): # Agendamentos só retorna list
        logger.error(f"Resposta inesperada: esperado list, recebido {type(data).__name__}")
        
        return None, AppointmentMessages.NOT_LIST.value
    
    appointments = []
    invalid_count = 0
    total = len(data)
    
    for idx, item in enumerate(data):
        try: # Converter JSON para Appointment
            appointments.append(Appointment.from_api(item))
        except KeyError as e: # Dado faltando
            invalid_count += 1
            logger.warning(f"Agendamento #{idx + 1} ignorado: campo '{e}' não encontrado. Dados: {item}")
        except TypeError as e: # Typagem errada
            invalid_count += 1
            logger.warning(f"Agendamento #{idx + 1} ignorando: tipo inválido - {e}. Dados: {item}")


    if invalid_count > 0: # Se tiver JSON invalidos
        logger.warning(f"{invalid_count} de {total} agendamentos foram ignorados")

        if not appointments: #Todos inválidos
            
            return None, AppointmentMessages.ALL_INVALIDS(invalid_count)
        else: #Existem válidos
            return appointments, AppointmentMessages.SOME_VALIDS(len(appointments), invalid_count)

    # Tudo certo
    return appointments, None   