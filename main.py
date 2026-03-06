import numpy as np
import matplotlib.pyplot as plt

investimento_inicial = 10000
dias_simulados = 252
numero_simulacoes = 1000
retorno_medio_diario = 0.0005
volatilidade_diaria = 0.015

resultados = np.zeros((dias_simulados, numero_simulacoes))
resultados[0] = investimento_inicial

for t in range(1, dias_simulados):
    choque_aleatorio = np.random.normal(loc=retorno_medio_diario, 
                                        scale=volatilidade_diaria, 
                                        size=numero_simulacoes)
    
    resultados[t] = resultados[t-1] * (1 + choque_aleatorio)

valores_finais = resultados[-1]

print("--- ANÁLISE DE RESULTADOS (Após 252 dias) ---")
print(f"Valor Médio Esperado: R$ {np.mean(valores_finais):.2f}")
print(f"Cenário Pessimista (Percentil 5%): R$ {np.percentile(valores_finais, 5):.2f}")
print(f"Cenário Otimista (Percentil 95%): R$ {np.percentile(valores_finais, 95):.2f}")
print("-" * 45)

plt.figure(figsize=(10, 6))
plt.plot(resultados, color='teal', alpha=0.03) 

plt.axhline(y=np.mean(valores_finais), color='red', linestyle='--', label='Média Final')

plt.title('Simulação de Monte Carlo: Evolução do Portfólio')
plt.xlabel('Dias Úteis')
plt.ylabel('Valor Acumulado (R$)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()