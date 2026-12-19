from model import *
from sklearn.preprocessing import OrdinalEncoder
import pickle

# To run: pytest -v test_modelos.py

# Instanciação das Classes
carregador = Carregador()
modelo = Model()
avaliador = Avaliador()
pipeline = Pipeline()

# Parâmetros    
url_dados = "C:/Users/Laura Di Pasqua/OneDrive/Documentos/Posgraduacao/Sprint_Qualidade/mvp-car-evaluation/car_evaluation/machine-learning/dados/car_data.csv"
colunas = ["buying", "maintainance", "doors", "persons", "lug_boot", "safety", "class"]

# Carga dos dados
dataset = carregador.carregar_dados(url_dados, colunas)

categories = [
    ['low', 'med', 'high', 'vhigh'],  # buying
    ['low', 'med', 'high', 'vhigh'],  # maintainance
    ['2', '3', '4', '5more'],         # doors
    ['2', '4', 'more'],               # persons
    ['small', 'med', 'big'],          # lug_boot
    ['low', 'med', 'high']            # safety
]
encoder = OrdinalEncoder(categories=categories, dtype=int)
dataset[colunas[:-1]] = encoder.fit_transform(dataset[colunas[:-1]])

array = dataset.values
X = array[:, 0:-1]
y = array[:, -1]
    

# Método para testar pipeline Random Forest a partir do arquivo correspondente
def test_modelo_rf():
    # Importando pipeline de Random Forest
    scaler_path = './machine-learning/scalers/standard_scaler_car_evaluation.pkl'
    with open(scaler_path, 'rb') as f:
        scaler = pickle.load(f)
    
    model_path = './machine-learning/models/cart_car_evaluation.pkl'
    modelo_rf = modelo.carrega_modelo(model_path)

    X_scaled = scaler.transform(dataset[colunas[:-1]])

    # Obtendo as métricas do Random Forest
    acuracia_rf = avaliador.avaliar(modelo_rf, X_scaled, y)
    
    # Testando as métricas do Random Forest    
    assert acuracia_rf >= 0.8
