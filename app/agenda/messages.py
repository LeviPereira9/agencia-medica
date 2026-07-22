from enum import Enum
from dataclasses import dataclass


class ErrorMessages(Enum):
    URL_ERROR = "Um erro inesperado ocorreu, tente novamente mais tarde."
    CONNECTION_ERROR = "Não foi possível conectar ao servidor no momento, tente novamente mais tarde."
    TIMEOUT_ERROR = "O servidor não respondeu dentro do tempo esperado. O serviço pode estar sobrecarregado. Tente novamente mais tarde."
    JSON_DECODE_ERROR = "O servidor retornou um formato de dados inválido."
    HTTP_404 = "Recurso não encontrado. Confira se o endereço que está buscando existe."
    HTTP_503 = "O Servidor está indisponível no momento. Tente novamente mais tarde."

    SQL_CONNECTION_ERROR = "Erro ao conectar ao banco de dados, tente novamente mais tarde."

    @staticmethod
    def HTTP_GENERIC(message:str):
        return f"O servidor retornou um erro inesperado: {message}. Tente novamente mais tarde."



class AppointmentMessages(Enum):
    NOT_LIST = "O servidor retornou um formato inesperado. Esperava-se uma lista de agendamentos."

    @staticmethod
    def ALL_INVALIDS(count: int):
        return f"Não foi possível processar nenhum agendamento. {count} registro(s) com formato inválido."
    
    @staticmethod
    def SOME_VALIDS(valid: int, invalid: int):
        return f"{valid} agendamento(s) carregados. {invalid} registros ignorados por formato inválido."


