import requests
from requests.exceptions import ConnectionError, Timeout, JSONDecodeError
import os
import logging
from .messages import ErrorMessages, AppointmentMessages

from app.models import Appointment;

logger = logging.getLogger(__name__)


def fetch(url:str):
    limit = 5

    try:
        response = requests.get(url, timeout=limit)

    except ConnectionError: #Erro de conexão

        logger.error(f"Erro de conexão ao acessar {url}")
        return None, ErrorMessages.CONNECTION_ERROR.value, 502
    
    except Timeout: #Erro tempo de req

        logger.error(f"Timeout ao acessar {url} (limite: {limit}s)")
        return None, ErrorMessages.TIMEOUT_ERROR.value, 504
    
    if response.status_code == 404: #Endpoint não encontrado
     
        logger.warning(f"GET {url} -> 404 Not Found")
        return None, ErrorMessages.HTTP_404.value, 404
    
    if response.status_code == 503:#Erro no serv

        logger.error(f"GET {url} -> 503 Service Unavaible")
        return None, ErrorMessages.HTTP_503.value, 503
    
    if response.status_code != 200: # Generics
        
        logger.error(f"GET {url} -> {response.status_code}")
        return None, ErrorMessages.HTTP_GENERIC(response.status_code), response.status_code
    
    try: #Parsear
        data = response.json()
    except JSONDecodeError as e: #N recebemos json

        logger.error(f"Erro ao decodificar JSON de {url}: {e}")
            
        return None, ErrorMessages.JSON_DECODE_ERROR.value, 502
    
    return data, None, 200

def fetch_appointments(scenario:str):
    url = os.getenv("API_URL")

    if not url:
        logger.error("URL da api não configurada. Verifique a variável de ambiente API_URL.")
        return None, ErrorMessages.URL_ERROR.value, 500

    if scenario:
        url += "?cenario=" + scenario

    data, error, code = fetch(url)

    if error: 
        return None, error, code
    
    if not isinstance(data, list): # Agendamentos só retorna list
        logger.error(f"Resposta inesperada: esperado list, recebido {type(data).__name__}")
        
        return None, AppointmentMessages.NOT_LIST.value, 502
    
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
            
            return None, AppointmentMessages.ALL_INVALIDS(invalid_count), 502
        else: #Existem válidos
            return appointments, AppointmentMessages.SOME_VALIDS(len(appointments), invalid_count), 200

    # Tudo certo
    return appointments, None, 200

def filter_appointments(appointments:list[Appointment], term:str):

    return [a for a in appointments if 
                term.casefold() in a.cpf.casefold() or
                term.casefold() in a.patient_name.casefold() or
                term.casefold() in a.medic_name.casefold()
                ]

def fetch_appointments_by(term:str, scenario:str):
    if not term: #Passou um termo vázio
        return None, "Inclua um termo válido", 400
    
    appointments, error, code = fetch_appointments(scenario)

    if appointments is None:
        return None, error, code
    
    filtered = filter_appointments(appointments, term)
    
    return filtered, error, code
