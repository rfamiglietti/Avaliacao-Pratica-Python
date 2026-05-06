# SMR - Sistema de Monitoramento de Rotas
# Módulo Principal: Interface de Entrada do Motorista
from logica_smr import analisar_velocidade


print("="*40)
print("SMR - PORTAL DE RETORNO DE ENTREGAS")
print("="*40)

# 1. Configuração do Sistema (Entradas Iniciais)
nome_motorista = input("Informe seu nome: ")
limite_diario = float(input("Defina o limite diário de quilometragem (km): "))
jornada_prevista = float(input("Informe a jornada de trabalho prevista (horas): "))

# Inicialização da lista de trechos
quilometragens_rota = []

print(f"\nConfiguração concluída para o motorista: {nome_motorista}")
print("-" * 40)

# 3. Entradas e Regras de Negócio
tempo_total = 0

# Regra de Fluxo: Laço while para validar o tempo
while tempo_total <= 0:
    tempo_total = float(input("\nInforme o tempo total gasto na rota (em horas): "))
    
    if tempo_total <= 0:
        print("Erro: O tempo deve ser um valor positivo. Por favor, tente novamente.")

# Solicitação de Paradas
paradas = int(input("Informe a quantidade de paradas não programadas: "))

# Regra de Bloqueio (If Aninhado): Verificação de Segurança
if paradas > 5:
    print("\n[ALERTA]: Verifique a segurança do veículo! Número de paradas acima do permitido.")
else:
    print("\n[SISTEMA]: Paradas dentro da normalidade. Prosseguindo para análise de metas...")


# 4. Processamento e Laços

# Entrada de Trechos: Laço para inserção dinâmica
print("\n--- Registro de Trechos Percorridos ---")
print("(Digite 0 ou um valor negativo para encerrar a inserção)")

while True:
    trecho = float(input("Km do trecho: "))
    if trecho <= 0:
        break
    quilometragens_rota.append(trecho)

# Varredura de Lista: Percorrendo e somando manualmente
distancia_total = 0
print("\nVerificando trechos registrados...")

for km in quilometragens_rota:
    print(f"-> Trecho processado: {km} km")
    distancia_total += km  # Soma manual conforme requisito

# Validação de Combustível: Garantindo o intervalo de 0 a 100
nivel_combustivel = -1
while nivel_combustivel < 0 or nivel_combustivel > 100:
    nivel_combustivel = float(input("\nInforme o nível de combustível inicial (0-100%): "))
    if not (0 <= nivel_combustivel <= 100):
        print("Erro: O nível de combustível deve estar entre 0 e 100.")


# 5. Saída de Dados e Lógica Final

# Chamada da sub-rotina de desempenho (importada no passo 3)
classificacao_viagem = analisar_velocidade(distancia_total, tempo_total)

# Operadores Lógicos: Verificação do Prêmio de Consistência
# Requisito: distância < limite E tempo <= jornada
ganhou_premio = (distancia_total < limite_diario) and (tempo_total <= jornada_prevista)

print("\n" + "="*40)
print(f"RELATÓRIO DE FINALIZAÇÃO - SMR")
print("="*40)
print(f"Motorista: {nome_motorista}")
print(f"Distância Total Percorrida: {distancia_total:.2f} km")
print(f"Classificação de Desempenho: {classificacao_viagem}")

# Lógica do Prêmio
if ganhou_premio:
    print("\n[RESULTADO]: Parabéns! Você atingiu as metas e ganhou o PRÊMIO DE CONSISTÊNCIA. 🏆")
else:
    print("\n[RESULTADO]: Metas de eficiência não atingidas. Continue focado na próxima rota.")

print("\n" + "-"*40)
print(f"Obrigado por utilizar o SMR. Tenha um ótimo descanso, {nome_motorista}!")
print("-" * 40)