APPOINTMENTS = [
    # Consultas confirmadas
    {
        "paciente": "Mariana Fernandes Silva",
        "cpf": "123.456.789-00",
        "medico": "Dr. João Carlos Souza",
        "especialidade": "Cardiologia",
        "data": "2026-07-25",
        "horario": "14:30",
        "convenio": "Unimed",
        "status": "confirmado"
    },
    {
        "paciente": "Carlos Alberto Pereira",
        "cpf": "987.654.321-00",
        "medico": "Dra. Ana Beatriz Cordeiro",
        "especialidade": "Dermatologia",
        "data": "2026-07-26",
        "horario": "09:00",
        "convenio": "Bradesco Saúde",
        "status": "pendente"
    },
    {
        "paciente": "Ana Paula Rodrigues",
        "cpf": "456.789.123-00",
        "medico": "Dr. Roberto Mendes",
        "especialidade": "Ortopedia",
        "data": "2026-07-26",
        "horario": "15:30",
        "convenio": "SulAmérica",
        "status": "confirmado"
    },
    {
        "paciente": "Pedro Henrique Santos",
        "cpf": "789.123.456-00",
        "medico": "Dra. Camila Nogueira",
        "especialidade": "Ginecologia",
        "data": "2026-07-27",
        "horario": "10:00",
        "convenio": "Amil",
        "status": "realizado"
    },
    {
        "paciente": "Fernanda Lima Costa",
        "cpf": "321.654.987-00",
        "medico": "Dr. Paulo Oliveira",
        "especialidade": "Neurologia",
        "data": "2026-07-27",
        "horario": "16:00",
        "convenio": "Unimed",
        "status": "confirmado"
    },
    {
        "paciente": "Ricardo José Almeida",
        "cpf": "654.987.321-00",
        "medico": "Dra. Mariana Fonseca",
        "especialidade": "Oftalmologia",
        "data": "2026-07-28",
        "horario": "08:30",
        "convenio": "Bradesco Saúde",
        "status": "pendente"
    },
    {
        "paciente": "Juliana Cristina Martins",
        "cpf": "147.258.369-00",
        "medico": "Dr. André Santos",
        "especialidade": "Psiquiatria",
        "data": "2026-07-28",
        "horario": "14:00",
        "convenio": "SulAmérica",
        "status": "cancelado"
    },
    {
        "paciente": "Marcos Vinícius Ferreira",
        "cpf": "258.369.147-00",
        "medico": "Dra. Patrícia Gomes",
        "especialidade": "Endocrinologia",
        "data": "2026-07-29",
        "horario": "11:00",
        "convenio": "Amil",
        "status": "confirmado"
    },
    {
        "paciente": "Carla Beatriz Oliveira",
        "cpf": "369.147.258-00",
        "medico": "Dr. Fernando Rocha",
        "especialidade": "Urologia",
        "data": "2026-07-29",
        "horario": "17:30",
        "convenio": "Unimed",
        "status": "realizado"
    },
    {
        "paciente": "Lucas Eduardo Pereira",
        "cpf": "741.852.963-00",
        "medico": "Dra. Renata Carvalho",
        "especialidade": "Pediatria",
        "data": "2026-07-30",
        "horario": "09:30",
        "convenio": "Bradesco Saúde",
        "status": "confirmado"
    },
    {
        "paciente": "Amanda Cristina Souza",
        "cpf": "852.963.741-00",
        "medico": "Dr. Gustavo Lima",
        "especialidade": "Gastroenterologia",
        "data": "2026-07-30",
        "horario": "15:00",
        "convenio": "SulAmérica",
        "status": "pendente"
    },
    {
        "paciente": "Rafael Augusto Costa",
        "cpf": "963.741.852-00",
        "medico": "Dra. Luciana Mendes",
        "especialidade": "Dermatologia",
        "data": "2026-07-31",
        "horario": "10:30",
        "convenio": "Amil",
        "status": "confirmado"
    },
    {
        "paciente": "Isabela Cristina Lima",
        "cpf": "159.357.486-00",
        "medico": "Dr. Alexandre Nunes",
        "especialidade": "Cardiologia",
        "data": "2026-08-01",
        "horario": "14:00",
        "convenio": "Unimed",
        "status": "confirmado"
    },
    {
        "paciente": "Thiago Henrique Santos",
        "cpf": "357.486.159-00",
        "medico": "Dra. Fernanda Alves",
        "especialidade": "Ortopedia",
        "data": "2026-08-01",
        "horario": "16:30",
        "convenio": "Bradesco Saúde",
        "status": "pendente"
    },
    {
        "paciente": "Patrícia Helena Rocha",
        "cpf": "486.159.357-00",
        "medico": "Dr. Carlos Eduardo Martins",
        "especialidade": "Neurologia",
        "data": "2026-08-02",
        "horario": "08:00",
        "convenio": "SulAmérica",
        "status": "confirmado"
    }
]

INVALIDS = [
    "Texto inválido",
    {"cpf": "formato incorreto"},
    {"data": "2025/12/31"},
    {"horario": "25:70"},
    {"status": "indefinido"},
    12345,
    {"paciente": "", "cpf": "000.000.000-00"},
    {"medico": "Dr. Inválido", "especialidade": ""}
]