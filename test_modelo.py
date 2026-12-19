import numpy as np
from sklearn.metrics import accuracy_score, f1_score
from sklearn.preprocessing import OrdinalEncoder
from model import Carregador, Pipeline

# To run: pytest -v test_modelos.py

URL_DADOS = "./machine-learning/dados/car_data.csv"
MODEL_PATH = "./machine-learning/pipelines/modelo_car_evaluation.pkl"
COLUNAS = ["buying", "maintainance", "doors", "persons", "lug_boot", "safety", "class"]

CATEGORIES = [
    ["low", "med", "high", "vhigh"],  # buying
    ["low", "med", "high", "vhigh"],  # maintainance
    ["2", "3", "4", "5more"],         # doors
    ["2", "4", "more"],               # persons
    ["small", "med", "big"],          # lug_boot
    ["low", "med", "high"],           # safety
]

# Thresholds aceitáveis definidos para aprovação do modelo
MIN_ACCURACY = 0.90
MIN_F1_WEIGHTED = 0.90
MIN_F1_MACRO = 0.85

def _carregar_dados_codificados():
    dataset = Carregador().carregar_dados(URL_DADOS, COLUNAS)
    encoder = OrdinalEncoder(categories=CATEGORIES, dtype=int)
    dataset[COLUNAS[:-1]] = encoder.fit_transform(dataset[COLUNAS[:-1]])
    X = dataset[COLUNAS[:-1]]
    y = dataset[COLUNAS[-1]]
    return X, y


def test_desempenho_modelo_dt():
    """Assegura que o modelo atende aos thresholds mínimos de desempenho."""
    X, y = _carregar_dados_codificados()
    modelo = Pipeline().carrega_pipeline(MODEL_PATH)
    y_pred = modelo.predict(X)

    acuracia = accuracy_score(y, y_pred)
    f1_weighted = f1_score(y, y_pred, average="weighted")
    f1_macro = f1_score(y, y_pred, average="macro")

    assert acuracia >= MIN_ACCURACY, f"Accuracy abaixo do limite: {acuracia:.4f} < {MIN_ACCURACY}"
    assert f1_weighted >= MIN_F1_WEIGHTED, f"F1 weighted abaixo do limite: {f1_weighted:.4f} < {MIN_F1_WEIGHTED}"
    assert f1_macro >= MIN_F1_MACRO, f"F1 macro abaixo do limite: {f1_macro:.4f} < {MIN_F1_MACRO}"


def test_predicoes_casos_esperados():
    """Valida predições esperadas para cenários conhecidos (sanidade)."""
    modelo = Pipeline().carrega_pipeline(MODEL_PATH)

    # [buying, maintainance, doors, persons, lug_boot, safety]
    caso_1 = np.array([[0, 0, 2, 1, 2, 0]])
    caso_2 = np.array([[0, 0, 2, 1, 2, 2]])

    assert modelo.predict(caso_1)[0] == "unacc" # safety = low
    assert modelo.predict(caso_2)[0] == "vgood" # safety = high
