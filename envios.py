class Envio:
    def __init__(self, id_envio, pais_origen, ciudad_origen, pais_destino, ciudad_destino, peso, precio_base, categorias):
        self.id_envio = id_envio
        self.pais_origen = pais_origen
        self.ciudad_origen = ciudad_origen
        self.pais_destino = pais_destino
        self.ciudad_destino = ciudad_destino
        self.peso = peso
        self.precio_base = precio_base
        self.categorias = categorias.split()

    def get_ciudad_origen(self):
        return self.ciudad_origen

    def get_ciudad_destino(self):
        return self.ciudad_destino

    def is_internacional(self):
        return self.pais_origen != self.pais_destino

    def get_peso(self):
        return self.peso

    def get_precio(self):
        return self.precio_base

    def get_categorias(self):
        return self.categorias