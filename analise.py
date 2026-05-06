import pandas as pd
import numpy as np

df = pd.read_csv("dados.csv")
print(df.head())

freq_conseq = df['consequencia'].value_counts().sort_index()
freq_rel_conseq = df['consequencia'].value_counts(normalize=True).sort_index()

tabela_conseq = pd.DataFrame({
    'Frequência': freq_conseq,
    'Frequência Relativa (%)': freq_rel_conseq * 100
})

print("\nTabela de Frequência - Consequência:")
print(tabela_conseq)

# Insight 1:
# A maior parte das ocorrências está concentrada em níveis baixos de consequencia,
# indicando que a maioria das manutenções não representa risco crítico a operação.

# Insight 2:
# A baixa frequência de valores altos de consequencia sugere que falhas graves são raras,
# mas quando ocorrem podem exigir atenção prioritária e ações preventivas.

bins = np.linspace(df['tempo_manutencao'].min(),
                   df['tempo_manutencao'].max(), 10)

df['classe_tempo'] = pd.cut(df['tempo_manutencao'], bins)

freq_tempo = df['classe_tempo'].value_counts().sort_index()
freq_rel_tempo = df['classe_tempo'].value_counts(normalize=True).sort_index()

tabela_tempo = pd.DataFrame({
    'Frequência': freq_tempo,
    'Frequência Relativa (%)': freq_rel_tempo * 100
})

print("\nTabela de Frequência - Tempo de Manutenção:")
print(tabela_tempo)