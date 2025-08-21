# Importa a biblioteca NumPy, que é usada para cálculos matemáticos avançados
import numpy as np

# Função que recebe uma lista de 9 números e calcula estatísticas
def calculate(list):
    # Verifica se a lista tem exatamente 9 elementos
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    # Converte a lista em uma matriz 3x3
    arr = np.array(list).reshape(3, 3)
    
    # Cria um dicionário com todos os cálculos necessários
    calculations = {
        'mean': [arr.mean(axis=0).tolist(), arr.mean(axis=1).tolist(), arr.mean().item()],
        'variance': [arr.var(axis=0).tolist(), arr.var(axis=1).tolist(), arr.var().item()],
        'standard deviation': [arr.std(axis=0).tolist(), arr.std(axis=1).tolist(), arr.std().item()],
        'max': [arr.max(axis=0).tolist(), arr.max(axis=1).tolist(), arr.max().item()],
        'min': [arr.min(axis=0).tolist(), arr.min(axis=1).tolist(), arr.min().item()],
        'sum': [arr.sum(axis=0).tolist(), arr.sum(axis=1).tolist(), arr.sum().item()]
    }
    
    # Retorna o dicionário
    return calculations
