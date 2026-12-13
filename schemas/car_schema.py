from pydantic import BaseModel
from typing import Optional, List
from model.car import Car
import json
import numpy as np

class CarSchema(BaseModel):
    """ Define como um novo carro a ser inserido deve ser representado
    """
    marca: str = "Peugeot"    
    placa: str = "BRA2E19"
    buying_price: int = 1
    maintenance: int = 1
    door: int = 2
    persons: int = 1
    lug_boot: int = 1
    safety: int = 1
    outcome: str = None
    
class CarViewSchema(BaseModel):
    """Define como um carro será retornado
    """
    id: int = 1
    marca: str = "Peugeot"    
    placa: str = "BRA2E19"
    buying_price: int = 1
    maintenance: int = 1
    door: int = 2
    persons: int = 1
    lug_boot: int = 1
    safety: int = 1
    outcome: str = None
    
class CarBuscaSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca.
    Ela será feita com base na placa do carro.
    """
    placa: str = "BRA2E19"

class ListaCarSchema(BaseModel):
    """Define como uma lista de carros será representada
    """
    car: List[CarSchema]

    
class CarDelSchema(BaseModel):
    """Define como um carro para deleção será representado
    """
    marca: str = "Peugeot"
    
# Apresenta apenas os dados de um paciente    
def apresenta_car(car: Car):
    """ Retorna uma representação do carro seguindo o schema definido em
        CarViewSchema.
    """
    return {
        "id": car.id,
        "marca": car.marca,        
        "placa": car.placa,
        "buying_price": car.buying_price,
        "maintenance": car.maintenance,
        "door": car.door,
        "persons": car.persons,
        "lug_boot": car.lug_boot,
        "safety": car.safety,        
        "outcome": car.outcome
    }
    
# Apresenta uma lista de pacientes
def apresenta_cars(cars: List[Car]):
    """ Retorna uma representação do carro seguindo o schema definido em
        CarViewSchema.
    """
    result = []
    for car in cars:
        result.append({
                "id": car.id,
                "marca": car.marca,                
                "placa": car.placa,
                "buying_price": car.buying_price,
                "maintenance": car.maintenance,
                "door": car.door,
                "persons": car.persons,
                "lug_boot": car.lug_boot,
                "safety": car.safety,        
                "outcome": car.outcome
        })

    return {"cars": result}

