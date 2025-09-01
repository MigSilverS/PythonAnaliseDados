import pandas as pd
import matplotlib.pyplot as plt

# Dados do tempo gasto no celular (em horas)
dados = {
    'Dia': ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo'],
    'Horas': [3.5, 4.2, 2.8, 5.0, 4.5, 6.0, 3.0]
}

# Criando DataFrame
df = pd.DataFrame(dados)

# Calculando a média de horas
media = df['Horas'].mean()

# Identificando maior e menor uso
maior_uso = df.loc[df['Horas'].idxmax()]
menor_uso = df.loc[df['Horas'].idxmin()]

# Exibindo os resultados
print(f"Média de horas: {media:.2f}")
print(f"Maior uso: {maior_uso['Dia']} com {maior_uso['Horas']} horas")
print(f"Menor uso: {menor_uso['Dia']} com {menor_uso['Horas']} horas")

# Criando gráfico de barras
plt.bar(df['Dia'], df['Horas'])
plt.title('Tempo gasto no celular por dia (em horas)')
plt.xlabel('Dia da Semana')
plt.ylabel('Horas')
plt.show()
