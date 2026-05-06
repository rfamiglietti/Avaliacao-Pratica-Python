def analisar_velocidade(distancia, tempo):
    """
    Calcula a velocidade média e retorna a classificação da viagem.
    Fórmula: Velocidade Média = Distância / Tempo
    """
    velocidade_media = distancia / tempo
    
    if velocidade_media > 110:
        return "Risco de Multa"
    elif 80 <= velocidade_media <= 110:
        return "Eficiente"
    elif 50 <= velocidade_media < 80:
        return "Lento"
    else:
        return "Congestionamento"