class Correo:
    def __init__(self):
        self.recargos = []
        self.impuestos = []
        self.envios = []

    def calcular_precio_neto(self, envio):
        precio_neto = envio.get_precio()
        for recargo in self.recargos:
            monto_recargo = recargo.aplica(envio)
            if monto_recargo:
                precio_neto += monto_recargo
        return precio_neto

    def calcular_precio_bruto(self, envio):
        precio_bruto = self.calcular_precio_neto(envio)
        for impuesto in self.impuestos:
            monto_impuesto = impuesto.aplica(envio)
            if monto_impuesto:
                precio_bruto += monto_impuesto
        return precio_bruto

    def agregar_recargo(self, recargo):
        self.recargos.append(recargo)

    def agregar_impuesto(self, impuesto):
        self.impuestos.append(impuesto)

    def agregar_envio(self, envio):
        self.envios.append(envio)

    def get_envios_internacionales(self):
        return [envio for envio in self.envios if envio.is_internacional()]

    def get_envio_propicio_a_perderse(self):
        if not self.envios:
            raise ValueError("No hay envíos disponibles")
        return min(self.envios, key=lambda envio: self.calcular_precio_bruto(envio))