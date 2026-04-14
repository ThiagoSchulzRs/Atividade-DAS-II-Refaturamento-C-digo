"""
Módulo de domínio para cálculo de frete.

Contém a lógica de negócio relacionada a frete, incluindo validações,
cálculos e aplicação de regras comerciais.
"""

class Frete:
    """Classe de domínio responsável pela lógica de negócio do frete."""
    VALOR_BASE = 10
    FRETE_MINIMO = 15
    DESCONTO_VIP = 0.2  # 20%
    TAXA_DISTANCIA = 0.5

    TIPO_CLIENTE_NORMAL = "NORMAL"
    TIPO_CLIENTE_VIP = "VIP"
    TIPOS_CLIENTE_VALIDOS = [TIPO_CLIENTE_NORMAL, TIPO_CLIENTE_VIP]

    def __init__(self, peso, distancia, tipo_cliente="NORMAL"):
        self.peso = peso
        self.distancia = distancia
        self.tipo_cliente = tipo_cliente.upper()
        self.valor_frete = None

    def validar(self):
        if self.peso is None or self.peso <= 0:
            return False, "Peso inválido"

        if self.distancia is None or self.distancia <= 0:
            return False, "Distância inválida"

        if self.tipo_cliente not in self.TIPOS_CLIENTE_VALIDOS:
            return False, f"Tipo de cliente deve ser {' ou '.join(self.TIPOS_CLIENTE_VALIDOS)}"

        return True, None

    def _calcular_valor_por_peso(self):
        if self.peso <= 1:
            return 5
        elif self.peso <= 5:
            return 10
        else:
            return 20

    def _calcular_valor_por_distancia(self):
        return self.distancia * self.TAXA_DISTANCIA

    def _aplicar_desconto(self, valor):
        if self.tipo_cliente == self.TIPO_CLIENTE_VIP:
            return valor * (1 - self.DESCONTO_VIP)
        return valor

    def _aplicar_frete_minimo(self, valor):
        return max(valor, self.FRETE_MINIMO)

    def calcular(self):
        valor_peso = self._calcular_valor_por_peso()
        valor_distancia = self._calcular_valor_por_distancia()

        total = self.VALOR_BASE + valor_peso + valor_distancia
        total = self._aplicar_desconto(total)
        total = self._aplicar_frete_minimo(total)

        self.valor_frete = round(total, 2)
        return self.valor_frete

    def para_dict(self):
        return {
            "peso": self.peso,
            "distancia": self.distancia,
            "tipo_cliente": self.tipo_cliente,
            "valor_frete": self.valor_frete
        }
