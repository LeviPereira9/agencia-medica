from dataclasses import dataclass
from datetime import datetime, date, time
from typing import Any
import sqlite3

@dataclass
class User:
    id: int
    name: str
    email: str
    createdAt: datetime

    @classmethod
    def from_row(cls, row: sqlite3.Row):
        return cls(
            id=row["ID_Usuario"],
            name=row["Nm_Usuario"],
            email=row["Ds_Email"],
            createdAt=row["Dt_CriadoEm"]
        )


@dataclass
class Appointment:
    cpf: str
    patient_name: str
    medic_name: str
    medic_specialty: str
    date: str
    hours: str
    insurance: str
    status: str

    @classmethod
    def from_api(cls, data:dict[str, Any]):
          return cls(
                cpf = data["cpf"],
                patient_name = data["paciente"],
                medic_name = data["medico"],
                medic_specialty = data["especialidade"],
                date = data["data"],
                hours = data["horario"],
                insurance = data["convenio"],
                status = data["status"]
          )

