/*
  --------------------------------------------------------------------------------------
  Função para obter a lista existente do servidor via requisição GET
  --------------------------------------------------------------------------------------
*/
const getList = async () => {
    let url = 'http://127.0.0.1:5000/cars';
    fetch(url, {
        method: 'get',
    })
        .then((response) => response.json())
        .then((data) => {
            data.cars.forEach(item => insertList(item.marca,
                item.placa,
                item.buying_price,
                item.maintenance,
                item.door,
                item.persons,
                item.lug_boot,
                item.safety,
                item.outcome
            ))
        })
        .catch((error) => {
            console.error('Error:', error);
        });
}

/*
  --------------------------------------------------------------------------------------
  Função para limpar a tabela antes de recarregar os dados
  --------------------------------------------------------------------------------------
*/
const clearTable = () => {
    var table = document.getElementById('myTable');
    // Remove todas as linhas exceto o cabeçalho (primeira linha)
    while (table.rows.length > 1) {
        table.deleteRow(1);
    }
}

/*
  --------------------------------------------------------------------------------------
  Função para recarregar a lista completa do servidor
  --------------------------------------------------------------------------------------
*/
const refreshList = async () => {
    clearTable();
    await getList();
}

/*
  --------------------------------------------------------------------------------------
  Chamada da função para carregamento inicial dos dados
  --------------------------------------------------------------------------------------
*/
// Carrega a lista apenas uma vez quando a página é carregada
document.addEventListener('DOMContentLoaded', function () {
    getList();
});

/*
  --------------------------------------------------------------------------------------
  Função para colocar um item na lista do servidor via requisição POST
  --------------------------------------------------------------------------------------
*/
const postItem = async (inputMarca, inputPlaca, inputBprice,
    inputMaint, inputDoor, inputPersons,
    inputLugboot, inputSafety) => {

    const formData = new FormData();
    formData.append('marca', inputMarca);
    formData.append('placa', inputPlaca);
    formData.append('buying_price', inputBprice);
    formData.append('maintenance', inputMaint);
    formData.append('door', inputDoor);
    formData.append('persons', inputPersons);
    formData.append('lug_boot', inputLugboot);
    formData.append('safety', inputSafety);

    let url = 'http://127.0.0.1:5000/car';
    return fetch(url, {
        method: 'post',
        body: formData
    })
        .then((response) => response.json())
        .then((data) => {
            return data; // Retorna os dados do carro com o diagnóstico
        })
        .catch((error) => {
            console.error('Error:', error);
            throw error;
        });
}

/*
  --------------------------------------------------------------------------------------
  Função para criar um botão close para cada item da lista
  --------------------------------------------------------------------------------------
*/
const insertDeleteButton = (parent) => {
    let span = document.createElement("span");
    let txt = document.createTextNode("\u00D7");
    span.className = "close";
    span.appendChild(txt);
    parent.appendChild(span);
}

/*
  --------------------------------------------------------------------------------------
  Função para remover um item da lista de acordo com o click no botão close
  --------------------------------------------------------------------------------------
*/
const removeElement = () => {
    let close = document.getElementsByClassName("close");
    var table = document.getElementById('myTable');
    let i;
    for (i = 0; i < close.length; i++) {
        close[i].onclick = function () {
            let div = this.parentElement.parentElement;
            const placaItem = div.getElementsByTagName('td')[1].innerHTML
            if (confirm("Você tem certeza?")) {
                div.remove()
                deleteItem(placaItem)
                alert("Removido!")
            }
        }
    }
}

/*
  --------------------------------------------------------------------------------------
  Função para deletar um item da lista do servidor via requisição DELETE
  --------------------------------------------------------------------------------------
*/
const deleteItem = (item) => {
    console.log(item)
    let url = 'http://127.0.0.1:5000/car?placa=' + item;
    fetch(url, {
        method: 'delete'
    })
        .then((response) => response.json())
        .catch((error) => {
            console.error('Error:', error);
        });
}

/*
  --------------------------------------------------------------------------------------
  Função para adicionar um novo carro na base
  --------------------------------------------------------------------------------------
*/
const newItem = async (event) => {
    event.preventDefault();

    let inputMarca = document.getElementById("newMarca").value;
    let inputPlaca = document.getElementById("newPlaca").value;
    let inputBprice = document.getElementById("newBprice").value;
    let inputMaint = document.getElementById("newMaintenance").value;
    let inputDoor = document.getElementById("newDoor").value;
    let inputPersons = document.getElementById("newPersons").value;
    let inputLugboot = document.getElementById("newLboot").value;
    let inputSafety = document.getElementById("newSafety").value;

    // Verifique se o nome do produto já existe antes de adicionar
    const checkUrl = `http://127.0.0.1:5000/car?placa=${inputPlaca}`;
    fetch(checkUrl, {
        method: 'get'
    })
        .then((response) => response.json())
        .then(async (data) => {
            if (data.car && data.cars.some(item => item.placa === inputPlaca)) {
                alert("O carro já está cadastrado.\nVerifique a placa e tente novamente.");
            } else if (inputPlaca === '') {
                alert("A placa não pode ser vazia!");
            } else if (isNaN(inputBprice) || isNaN(inputMaint) || isNaN(inputDoor) || isNaN(inputPersons) || isNaN(inputLugboot) || isNaN(inputSafety)) {
                alert("Esse(s) campo(s) precisam ser preenchidos!");
            } else {
                try {
                    // Envia os dados para o servidor e aguarda a resposta com o diagnóstico
                    const result = await postItem(inputMarca, inputPlaca, inputBprice, inputMaint, inputDoor, inputPersons, inputLugboot, inputSafety);
                    // Limpa o formulário
                    document.getElementById("newMarca").value = "";
                    document.getElementById("newPlaca").value = "";
                    document.getElementById("newBprice").value = "";
                    document.getElementById("newMaintenance").value = "";
                    document.getElementById("newDoor").value = "";
                    document.getElementById("newPersons").value = "";
                    document.getElementById("newLboot").value = "";
                    document.getElementById("newSafety").value = "";

                    // Recarrega a lista completa para mostrar o novo paciente com o diagnóstico
                    await refreshList();

                    // Mostra mensagem de sucesso com o diagnóstico
                    const diagnostico = result.outcome === "unacc" ? "Não aceitável" : result.outcome === "acc" ? "Aceitável" : result.outcome === "good" ? "Bom" : "Muito Bom";
                    alert(`Carro adicionado com sucesso!\nAvaliação: ${diagnostico}`);

                    // Scroll para a tabela para mostrar o novo resultado
                    document.querySelector('.items').scrollIntoView({
                        behavior: 'smooth',
                        block: 'center'
                    });

                } catch (error) {
                    console.error('Erro ao adicionar carro:', error);
                    alert("Erro ao adicionar carro. Tente novamente.");
                }
            }
        })
        .catch((error) => {
            console.error('Error:', error);
            alert("Erro ao verificar carro existente. Tente novamente.");
        });
}

/*
  --------------------------------------------------------------------------------------
  Função para inserir items na lista apresentada
  --------------------------------------------------------------------------------------
*/
/* Mapeio de categorias do modelo de machine learning para entendimento humano*/

const CAR_CATEGORY_LABELS = {
    buying_price: { 0: "baixo", 1: "médio", 2: "alto", 3: "muito alto" },
    maintenance: { 0: "baixa", 1: "média", 2: "alta", 3: "muito alta" },
    door: { 0: "2", 1: "3", 2: "4", 3: "5 ou mais" },
    persons: { 0: "2", 1: "4", 2: "5 ou mais" },
    lug_boot: { 0: "pequeno", 1: "médio", 2: "grande" },
    safety: { 0: "baixa", 1: "média", 2: "alta" },
};

const insertList = (marca, placa, buying_price, maintenance, door, persons, lug_boot, safety, outcome) => {
    var item = [marca, placa, CAR_CATEGORY_LABELS.buying_price[buying_price] ?? buying_price,
        CAR_CATEGORY_LABELS.maintenance[maintenance] ?? maintenance,
        CAR_CATEGORY_LABELS.door[door] ?? door,
        CAR_CATEGORY_LABELS.persons[persons] ?? persons,
        CAR_CATEGORY_LABELS.lug_boot[lug_boot] ?? lug_boot,
        CAR_CATEGORY_LABELS.safety[safety] ?? safety,
    ];
    var table = document.getElementById('myTable');
    var row = table.insertRow();

    // Insere as células com os dados do carro
    for (var i = 0; i < item.length; i++) {
        var cell = row.insertCell(i);
        cell.textContent = item[i];
    }

    // Insere a célula do diagnóstico com styling
    var diagnosticCell = row.insertCell(item.length);
    const diagnosticText = outcome === "unacc" ? "Não aceitável" : outcome === "acc" ? "Aceitável" : outcome === "good" ? "Bom" : "Muito Bom";
    diagnosticCell.textContent = diagnosticText;

    // // Aplica styling baseado no diagnóstico
    if (outcome === "unacc") {
        diagnosticCell.className = "diagnostic-unacc";
    } else if (outcome === "acc") {
        diagnosticCell.className = "diagnostic-acc";
    } else if (outcome === "good") {
        diagnosticCell.className = "diagnostic-good";
    } else {
        diagnosticCell.className = "diagnostic-vgood";
    }

    // Insere o botão de deletar
    var deleteCell = row.insertCell(-1);
    insertDeleteButton(deleteCell);

    removeElement();
}