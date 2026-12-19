import numpy as np

class PreProcessador:

    def __init__(self):
        """Inicializa o preprocessador"""
        pass
    
    
    def preparar_form(self, form):
        """ Prepara os dados recebidos do front para serem usados no modelo. """
        X_input = np.array([form.buying_price, 
                            form.maintenance, 
                            form.door, 
                            form.persons, 
                            form.lug_boot, 
                            form.safety
                        ])
        # Faremos o reshape para que o modelo entenda que estamos passando
        X_input = X_input.reshape(1, -1)
        return X_input    

