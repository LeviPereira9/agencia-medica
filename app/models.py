from dataclasses import dataclass
from datetime import datetime, date, time
from typing import Any

@dataclass
class User:
    id: int
    name: str
    email: str
    createdAt: datetime

    @classmethod
    def from_api(cls, data: dict[str, Any]):
        return cls(
            id=data["ID_Usuario"],
            name=data["Nm_Usuario"],
            email=data["Ds_Email"],
            createdAt=data["Dt_CriadoEm"]
        )


@dataclass
class Appointment:
    cpf: str
    patient_name: str
    medic_name: str
    medic_specialty: str
    date: date
    hours: time
    insurance: str
    status: str

    @classmethod
    def from_api(cls, data:dict[str, Any]):
          return cls(
                cpf = data["cpf"],
                patient_name = data["paciente"],
                medic_name = data["medico"],
                medic_specialty = data["especialidade"],
                date = datetime.strptime(data["data"], "%Y-%m-%d").date,
                hours = datetime.strftime(data["horario"], "%H:%M").time,
                insurance = data["convenio"],
                status = data["status"]
          )

