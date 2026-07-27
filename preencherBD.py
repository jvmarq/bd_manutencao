import numpy as np
import random
import pandas as pd
from datetime import date

mans = ['PRED','PREV','COR']
ativos = pd.read_excel('ativos.xlsx')
banco_dados = []
rng = np.random.default_rng(13)
total_dados = 500000


for i in range(total_dados):
    
    ## Criação da data da realização da manutenção
    ano_man = rng.integers(low = 2021, high = 2026, size = None)
    mes_man = rng.integers(low = 1, high = 12, size = None)

    if mes_man == 2:
        dia_man = rng.integers(low = 1, high = 28, size = None)
    else: 
        dia_man = rng.integers(low = 1, high = 30, size = None)
    
    data_man = date(ano_man, mes_man, dia_man)
    
    ## Cálculo da idade do ativo para peso do tipo de manutenção
    tag = random.choice(ativos["TAG"])
    idade = ano_man - ativos.loc[ativos['TAG'] == tag, 'ANO_FABRICACAO'].iloc[0]

    ## Definição dos pesos para escolha aleatória. Conforme o ativo envelhece, mais chance de ser realizada uma manutenção corretiva    
    k = 5
    ruido = rng.normal(0, 0.05)
    cor = min(max(idade / (idade + k) + ruido, 0), 1)
    prev = (1 - cor)*0.6
    pred = (1 - cor)*0.4

    ## Escolha do tipo de manutenção, tempo ocioso, tempo de reparo, custos e total de manutentores
    multiplicador = rng.uniform(low = 0.5, high = 2.3, size = None)
    man = random.choices(mans, weights=[pred, prev, cor])[0]
    custo = multiplicador*rng.uniform(low = 0.1, high = 10000, size = None)
    total_manut = rng.integers(low = 1, high = 5, size = None)

    ## Caso a manutenção seja corretiva, definir o tempo que o ativo operou até a falha
    if man == 'COR':
        tempo_falha = multiplicador*rng.uniform(low = 100, high = 2300, size = None)
        tempo_reparo = multiplicador*rng.uniform(low = 0.5, high = 10, size = None)

    else: 
        tempo_falha = 0
        tempo_reparo = 0
    
    if man == 'PRED':
        tempo_ocioso = rng.uniform(low = 0.5, high = 2, size = None)
    else:
        tempo_ocioso = tempo_reparo+multiplicador*rng.uniform(low = 1, high = 15, size = None)

    ## Alimentação do banco de dados
    banco_dados.append({
        'TAG': tag,
        'MANUTENCAO': man,
        'DATA': data_man,
        'TEMPO_REPARO': tempo_reparo,
        'TEMPO_OCIOSO': tempo_ocioso,
        'TEMPO_FALHA': tempo_falha,
        'MANUTENTORES': total_manut,
        'CUSTO': custo
    })

## Transformando o banco de dados em um arquivo CSV
dados = pd.DataFrame(banco_dados)
dados['DATA'] = pd.to_datetime(dados['DATA'])
dados.sort_values(by = 'DATA', ascending = True, inplace = True)
dados['DATA'] = dados['DATA'].dt.strftime('%d/%m/%Y')
dados.to_csv('banco_manutencao.csv', index=False)

