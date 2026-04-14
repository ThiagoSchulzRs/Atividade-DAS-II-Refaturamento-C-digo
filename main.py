from controllers.frete_controller import FreteController


def main():
    """Executa exemplos de cálculo de frete."""
    controller = FreteController()

    # Exemplo 1: Frete normal
    print("EXEMPLO 1: Cliente NORMAL")
    request1 = {
        "peso": 2.5,
        "distancia": 100,
        "tipo_cliente": "NORMAL"
    }
    resposta1 = controller.calcular_frete(request1)
    print(resposta1)
    print()

    # Exemplo 2: Cliente VIP (com desconto)
    print("EXEMPLO 2: Cliente VIP (com desconto)")
    request2 = {
        "peso": 2.5,
        "distancia": 100,
        "tipo_cliente": "VIP"
    }
    resposta2 = controller.calcular_frete(request2)
    print(resposta2)
    print()

    # Exemplo 3: Frete muito leve (aplicar mínimo)
    print("EXEMPLO 3: Frete muito leve (aplicar mínimo)")
    request3 = {
        "peso": 0.5,
        "distancia": 10,
        "tipo_cliente": "NORMAL"
    }
    resposta3 = controller.calcular_frete(request3)
    print(resposta3)
    print()

    # Exemplo 4: Erro - peso inválido
    print("EXEMPLO 4: ERRO - Peso inválido")
    request4 = {
        "peso": -5,
        "distancia": 100,
        "tipo_cliente": "NORMAL"
    }
    resposta4 = controller.calcular_frete(request4)
    print(resposta4)
    print()

    # Exemplo 5: Erro - distância inválida
    print("EXEMPLO 5: ERRO - Distância inválida")
    request5 = {
        "peso": 5,
        "distancia": None,
        "tipo_cliente": "NORMAL"
    }
    resposta5 = controller.calcular_frete(request5)
    print(resposta5)


if __name__ == "__main__":
    main()
