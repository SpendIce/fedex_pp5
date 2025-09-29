class FactoryRecargo:
    def create_recargo(self, tipo, param):
        recargos = {
            "categorico": RecargoCategorico(param),
            "sobrepeso": RecargoSobrepeso(param),
            #"arbitrario": RecargoArbitrario(param)
        }

        clase_recargo = recargos.get(tipo)
        if clase_recargo:
            return clase_recargo
        raise ValueError(f"Tipo de recargo '{tipo}' no válido")

class RecargoCategorico:
    def __init__(self, categoria):
        self.categoria = categoria
    def aplica(self, envio):
        if self.categoria in envio.get_categorias():
            return envio.get_precio()/10

class RecargoSobrepeso:
    def __init__(self, peso_minimo):
        self.peso_minimo = peso_minimo
    def aplica(self, envio):
        if envio.get_peso() > self.peso_minimo:
            return 80
"""
class RecargoArbitrario:
    def __init__(self, monto):
        self.monto = monto
    def aplica(self, envio):
        return self.monto
"""