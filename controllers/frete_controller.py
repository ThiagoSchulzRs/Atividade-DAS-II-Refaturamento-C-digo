"""
Módulo com controllers para frete.

Responsável por orquestrar requisições, instanciar o domínio
e retornar respostas formatadas.
"""

from domain.frete import Frete


class FreteController:
    def calcular_frete(self, request):
        try:
            peso = request.get("peso")
            distancia = request.get("distancia")
            tipo_cliente = request.get("tipo_cliente", "NORMAL")

            frete = Frete(peso, distancia, tipo_cliente)

            eh_valido, mensagem_erro = frete.validar()
            if not eh_valido:
                return {
                    "erro": mensagem_erro,
                    "status_code": 400
                }

            # 4. Calcular
            frete.calcular()

            # 5. Retornar resposta
            return {
                **frete.para_dict(),
                "status_code": 200
            }

        except Exception as e:
            return {
                "erro": str(e),
                "status_code": 500
            }
