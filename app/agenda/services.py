import requests
from requests.exceptions import ConnectionError, Timeout, JSONDecodeError
import os
import logging

from models import Appointment;

logger = logging.getLogger(__name__)


def fetch(url:str):

    # Config correta 
    if not url:
        msg = "URL da api não configurada. Verifique a variável de ambiente API_URL."
        logger.error(msg)
        return None, msg

    limit = 5

    try:
        response = requests.get(url, timeout=limit)

    except ConnectionError: #Erro de conexão

        msg = "Não foi possível conectar ao servidor. Verifique sua conexão com a internet e tente novamente."

        logger.error(f"Erro de conexão ao acessar {url}")
        return None, msg
    
    except Timeout: #Erro tempo de req

        msg = "O servidor não respondeu dentro do tempo esperado. O serviço pode estar sobrecarregado. Tente novamente mais tarde."

        logger.error(f"Timeout ao acessar {url} (limite: {limit}s)")
        return None, msg
    
    try: #Parsear
        data = response.json()
   
    except JSONDecodeError as e: #N recebemos json
        msg = "A API retornou um formato de dados inválido."
        logger.error(f"Erro ao decodificar JSON de {url}: {e}")
            
        return None, msg
    
    if response.status_code == 404: #Endpoint não encontrado
        msg = "Recurso não encontrado."
        logger.warning(f"GET {url} -> 404 Not Found")
        return None, msg
    
    if response.status_code == 500:#Erro no serv
        msg = "O Servidor está com problemas internos. Tente novamente mais tarde."
        logger.error(f"GET {url} -> 500 Internal Server Error")
        return None, msg
    
    if response.status_code != 200: # Generics
        msg = f"O servidor retornou um erro inesperado: Código {response.status_code}. Tente novamente mais tarde."
        logger.error(f"GET {url} -> {response.status_code}")
        return None, msg
    
    return data, None

def fetch_appointments():
    url = os.getenv("API_URL")

    data, error = fetch(url)

    if error: 
        return None, error
    
    if not isinstance(data, list): # Agendamentos só retorna list
        msg = "A API retornou um formato inesperado. Esperava-se uma lista de agendamentos."
        logger.error(f"Resposta inesperada: esperado list, recebido {type(data).__name__}")
        return None, msg
    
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
            msg = f"Não foi possível processar nenhum agendamento. {invalid_count} registro(s) com formato inválido."
            
            return None, msg
        else: #Existem válidos
            msg = f"{len(appointments)} agendamento(s) carregados. {invalid_count} registros ignorados por formato inválido."
            return appointments, 

    # Tudo certo
    return appointments, None   