
// tabulator placeholder

//=============== Criar tabela ===============
const table = new Tabulator("#table-appointment", {
    layout: "fitColumns",
    placeholder: "Carregando...",
    columns:[
        {title: "Data", field: "date"},
        {title: "Horário", field: "hours"},
        {title: "Paciente", field: "patient_name"},
        {title: "CPF", field: "cpf"},
        {title: "Médico", field: "medic_name"},
        {title: "Especialdiade", field: "medic_specialty"},
        {title: "Convênio", field: "insurance"},
        {title: "Status", field: "status"}
    ]
})

//me
const messageDiv = document.getElementById("message");

//=============== fetch para pegar as agendas ou buscar ===============
async function getAppointments(search){

    messageDiv.textContent = "";
    table.options.placeholder = "Carregando...";
    table.setData([]);
    
    const scenario = document.getElementById("scenario").value;
    const params = new URLSearchParams();

    if(scenario != null && scenario.trim() !== ""){
        params.append('cenario', scenario.trim());
    }

    if(search != null && search.trim() !== ""){
        params.append('busca', search.trim());
    }
    
    const url = `/api/agendamentos${params.toString() ? '?' + params.toString() : ''}`;
    
    try{
        const response = await fetch(url);
        const data = await response.json();

        if(!response.ok || data.error){
            throw new Error(data.error || "Ocorreu um erro inesperado.");
        }

        if(data.warning){
            messageDiv.textContent = data.warning;
        }

        table.options.placeholder = "Nenhum agendamento encontrado.";
        table.setData(data.agendamentos)
    } catch (e){
        table.options.placeholder = e.message;
        table.setData([]);
    }

}

//=============== Search Bar =============== 
let debounceTimer;
let searchBarContent = ""; 

document.getElementById("search").addEventListener("input", (event) => {
    clearTimeout(debounceTimer);

    searchBarContent = event.target.value; 

    debounceTimer = setTimeout(() => {
        getAppointments(searchBarContent);
    }, 400);
});

document.getElementById("searchButton").addEventListener("click", (e) => {
    getAppointments(searchBarContent)
})

//=============== cenários ===============
document.getElementById("scenario").addEventListener("change", (event)=>{
    getAppointments(searchBarContent);
})

// =============== Init ===============
getAppointments();