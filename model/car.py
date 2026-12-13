from openpyxl.drawing import spreadsheet_drawing
from sqlalchemy import Column, String, Integer, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from  model import Base


class Car(Base):
    __tablename__ = 'car'
    
    id = Column(Integer, primary_key=True)
    marca = Column("Marca", String(50))    
    placa = Column("Placa", String(50), unique=True)
    buying_price= Column("BuyingPrice", Integer)
    maintenance = Column("Maintenance", Integer)
    door = Column("Door", Integer)
    persons = Column("Persons", Integer)
    lug_boot = Column("LuggageBoot", Integer)
    safety = Column("Safety", Integer)
    outcome = Column("CarEvaluation", String(50), nullable=True)
    data_insercao = Column(DateTime, default=datetime.now())
    
    def __init__(self, marca: str, placa: str, buying_price:int, maintenance:int, door:int, persons:str,
                 lug_boot:int, safety:int, outcome:str, 
                 data_insercao:Union[DateTime, None] = None):
        """
        Cria um Carro

        Arguments:
            buying price: categoria de preço (very high, high, medium, low)
            maintenance: preço de manutenção (very high, high, medium, low)
            doors: number of doors (2, 3, 4, 5more)
            persons: capacity in terms of persons to carry (2, 4, more)
            lug_boot: the size of luggage boot (small, medium, high)
            safety: estimated safety of the car (low, medium, high)            
            outcome: car evaluation (unacceptable, acceptable, good, very good)
            data_insercao: data de quando o carro foi inserido à base
        """
        self.marca = marca        
        self.placa = placa
        self.buying_price= buying_price
        self.maintenance = maintenance
        self.door = door
        self.persons = persons
        self.lug_boot = lug_boot
        self.safety = safety
        self.outcome = outcome

        # se não for informada, será o data exata da inserção no banco
        if data_insercao:
            self.data_insercao = data_insercao