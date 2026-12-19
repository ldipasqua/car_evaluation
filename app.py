from schemas import CarViewSchema
from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote

from sqlalchemy.exc import IntegrityError

from model import *
from logger import logger
from schemas import *
from flask_cors import CORS


# Instanciando o objeto OpenAPI
info = Info(title="Minha API", version="1.0.0")
app = OpenAPI(
    __name__, info=info, static_folder="front-end", static_url_path="/front"
)
CORS(app)

# Definindo tags para agrupamento das rotas
home_tag = Tag(
    name="Documentação",
    description="Seleção de documentação: Swagger, Redoc ou RapiDoc",
)
car_tag = Tag(
    name="Carros",
    description="Adição, visualização, remoção e avaliação de carros",
)


# Rota home - redireciona para o frontend
@app.get("/", tags=[home_tag])
def home():
    """Redireciona para o index.html do frontend."""
    return redirect("/front/index.html")


# Rota para documentação OpenAPI
@app.get("/docs", tags=[home_tag])
def docs():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação."""
    return redirect("/openapi")


# Rota de listagem de carros
@app.get(
    "/cars",
    tags=[car_tag],
    responses={"200": CarViewSchema, "404": ErrorSchema},
)
def get_cars():
    """Lista todos os carros cadastrados na base
    Args:
       none

    Returns:
        list: lista de carros cadastrados na base
    """
    logger.debug("Coletando dados sobre todos os carros")
    # Criando conexão com a base
    session = Session()
    # Buscando todos os carros
    cars = session.query(Car).all()

    if not cars:
        # Se não houver carros cadastrados
        return {"carros": []}, 200
    else:
        logger.debug(f"%d carros econtrados" % len(cars))
        print(cars)
        return apresenta_cars(cars), 200


# Rota de adição de carro
@app.post(
    "/car",
    tags=[car_tag],
    responses={
        "200": CarViewSchema,
        "400": ErrorSchema,
        "409": ErrorSchema,
    },
)
def predict(form: CarSchema):
    """Adiciona um novo carro à base de dados
    Retorna uma representação dos carros e diagnósticos associados.

    """
    # Instanciando classes
    preprocessador = PreProcessador()
    pipeline = Pipeline()

    # Recuperando os dados do formulário
    marca = form.marca    
    placa = form.placa
    buying_price = form.buying_price
    maintenance = form.maintenance
    door = form.door
    persons = form.persons
    lug_boot = form.lug_boot
    safety = form.safety

    # Preparando os dados para o modelo
    X_input = preprocessador.preparar_form(form)
    X_scaled = preprocessador.scaler(X_input)
    # Carregando modelo
    model_path = "./machine-learning/models/cart_car_evaluation.pkl"
    modelo = Model().carrega_modelo(model_path)
    # Realizando a predição
    outcome = str(modelo.predict(X_scaled)[0])

    car = Car(
        marca=marca,        
        placa=placa,
        buying_price=buying_price,
        maintenance=maintenance,
        door=door,
        persons=persons,
        lug_boot=lug_boot,
        safety=safety,        
        outcome=outcome,
    )
    logger.debug(f"Adicionando carro de placa: '{car.placa}'")

    try:
        # Criando conexão com a base
        session = Session()

        # Checando se o carro já existe na base
        if session.query(Car).filter(Car.placa == form.placa).first():
            error_msg = "Carro já existente na base :/"
            logger.warning(
                f"Erro ao adicionar carro '{car.placa}', {error_msg}"
            )
            return {"message": error_msg}, 409

        # Adicionando carro
        session.add(car)
        # Efetivando o comando de adição
        session.commit()
        # Concluindo a transação
        logger.debug(f"Adicionado carro de placa: '{car.placa}'")
        return apresenta_car(car), 200

    # Caso ocorra algum erro na adição
    except Exception as e:
        error_msg = "Não foi possível salvar novo item :/"
        logger.warning(
            f"Erro ao adicionar o carro '{car.marca}', {error_msg}"
        )
        return {"message": error_msg}, 400


# Métodos baseados em nome
# Rota de busca de carro por placa
@app.get(
    "/car",
    tags=[car_tag],
    responses={"200": CarViewSchema, "404": ErrorSchema},
)
def get_car(query: CarBuscaSchema):
    """Faz a busca por um carro cadastrado na base a partir da placa

    Args:
        placa (str): placa do carro

    Returns:
        dict: representação do carro e diagnóstico associado
    """

    car_placa = query.placa
    logger.debug(f"Coletando dados sobre o carro #{car_placa}")
    # criando conexão com a base
    session = Session()
    # fazendo a busca
    car = (
        session.query(Car).filter(Car.placa == car_placa).first()
    )

    if not car:
        # se o carro não foi encontrado
        error_msg = f"Carro com placa {car_placa} não encontrado na base :/"
        logger.warning(
            f"Erro ao buscar o carro com placa '{car_placa}', {error_msg}"
        )
        return {"mesage": error_msg}, 404
    else:
        logger.debug(f"Carro econtrado: '{car.placa}'")
        # retorna a representação do carro
        return apresenta_car(car), 200


# # Rota de remoção do carro por placa
@app.delete(
    "/car",
    tags=[car_tag],
    responses={"200": CarViewSchema, "404": ErrorSchema},
)
def delete_car(query: CarBuscaSchema):
    """Remove um carro cadastrado na base a partir da placa

    Args:
        placa (str): nome da placa

    Returns:
        msg: Mensagem de sucesso ou erro
    """

    car_placa = unquote(query.placa)
    logger.debug(f"Deletando dados do carro com numero de placa {car_placa}")

    # Criando conexão com a base
    session = Session()

    # Buscando carro por placa
    car = (
        session.query(Car).filter(Car.placa == car_placa).first()
    )

    if not car:
        error_msg = "Carro não encontrado na base :/"
        logger.warning(
            f"Erro ao deletar o carro com placa '{car_placa}', {error_msg}"
        )
        return {"message": error_msg}, 404
    else:
        session.delete(car)
        session.commit()
        logger.debug(f"Deletado carro com placa {car_placa}")
        return {
            "message": f"Carro com placa {car_placa} removido com sucesso!"
        }, 200


if __name__ == "__main__":
    app.run(debug=True)
