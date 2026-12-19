# A Oficina Online

O diagnóstico antes da sua compra

MVP da Pós-graduação em Engenharia de Software - PUC-Rio (Laura Di Pasqua)

---

A aplicação web "A Oficina Online" foi desenvolvida para dar suporte ao usuário de saber se o carro é considerado Não aceitável, Aceitável, Bom ou Muito bom, de acordo com as características:

* Preço de compra
* Custo de manutenção
* Quantidade de portas
* Quantidade de passageiros
* Tamanho do porta-malas
* Nível estimado de segurança do carro

Para poder identificar cada carro, o usuário poderá inserir a marca e número de placa.

---

A aplicação web utiliza um modelo de machine learning para poder classificar o carro utilizando as informações fornecidas pelo usuário. O algoritmo fará uma predição e salvará os resultados numa base de dados.

Para treinar o algoritmo foi utilizado um dataset da UCI:
https://archive.ics.uci.edu/dataset/19/car+evaluation

---

O notebook contendo o processo de criação do modelo de machine learning encontra-se na pasta:
https://github.com/ldipasqua/car_evaluation/blob/main/machine-learning/MVP_Car_Evaluation.ipynb

---

A apresentação do modelo junto com a aplicação web se encontra em formato de vídeo no youtube:

https://www.youtube.com/watch?v=FzHxdpAE8rs

---

## Instalação

Será necessário ter todas as libs python listadas no requirements.txt instaladas. Após clonar o repositório, é necessário ir ao diretório raiz, pelo terminal para poder executar os comandos descritos abaixo.

> É fortemente recomendado o uso de ambientes virtuais do tipo [virtualenv](https://virtualenv.pypa.io/en/latest/installation.html).

Uma vez criado um ambiente, para ativá-lo, execute o comando:

```bash
(base)$ conda activate env
```


Automáticamente ficará em andamento o ambiente "env". Para instalar as dependências descritas no arquivo 'requirements.txt' do projeto execute o comando:

```
(env)$ pip install -r requirements.txt
```

Para executar a API  basta executar:

```
(env)$ flask run --host 0.0.0.0 --port 5000
```
Abra o [http://localhost:5000/#/](http://localhost:5000/#/) no navegador para verificar o status do site em execução.

---

## Fluxo de navegação e Uso da Interface

![Interface Principal](/img/img1.png)

A interface do site apresenta um formulário onde o usuário poderá inserir os dados do carro. Na parte inferior se apresenta uma tabela para visualizar os dados já cadastrados na base na medida que o usuário vai inserindo novos carros.

![Interface Principal](/img/img2.png)

O usuário logo depois de inserir os dados e selecionar as características do carro, clicando no botão "Avaliar", vai receber uma mensagem da consola com a predição do modelo de machine learning.

![Interface Principal](/img/img3.png)

Finalmente, o carro se adicionará na tabela junto com a predição feita pelo modelo.

![Interface Principal](/img/img4.png)

