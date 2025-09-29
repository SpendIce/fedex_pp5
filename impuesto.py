class FactoryImpuesto:
    def create_impuesto(self, tipo):
        impuestos = {
            "iva": ImpuestoIVA(),
            "multicategoria": ImpuestoMulticategoria(),
            "aduanero": ImpuestoAduanero(),
            #"extraño": ImpuestoExtraño(),
            "municipal": ImpuestoMunicipal()

        }

        clase_impuesto = impuestos.get(tipo)
        if clase_impuesto:
            return clase_impuesto
        raise ValueError(f"Tipo de impuesto '{tipo}' no válido")

class ImpuestoIVA:
    def aplica(self, envio):
        return envio.get_precio()/5

class ImpuestoMulticategoria:
    def aplica(self, envio):
        if envio.get_categorias().len() > 2:
            return envio.get_precio()/100

class ImpuestoAduanero:
    def aplica(self, envio):
        if envio.is_internacional():
            return envio.get_precio()/2
"""
class ImpuestoExtraño:
    def aplica(self, envio):
        if envio.get_precio() % 2 == 0:
            return envio.get_precio()/10
"""

class ImpuestoMunicipal:
    def aplica(self, envio):
        if not envio.is_internacional() and envio.get_ciudad_destino() == envio.get_ciudad_origen():
            return envio.get_precio()/20