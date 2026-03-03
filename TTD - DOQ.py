import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random

# Lendo todos os arquivos e salvando a aba 'PBI' o nome com as strings finais exceto a extensão ".xlsx"

df_JAN = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - JAN25.xlsx', sheet_name='PBI')
df_FEV = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - FEV25.xlsx', sheet_name='PBI')
df_MAR = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - MAR25.xlsx', sheet_name='PBI')
df_ABR = pd.read_excel('/content/F 0576 - Diário Qualidade Soja - AAR - ABR25.xlsx', sheet_name='PBI')
df_MAI = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - MAI25.xlsx', sheet_name='PBI')
df_JUN = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - JUN25.xlsx', sheet_name='PBI')
df_JUL = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - JUL25.xlsx', sheet_name='PBI')
df_AGO = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR- AGO25.xlsx', sheet_name='PBI')
df_SET = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR- SET25.xlsx', sheet_name='PBI')
df_OUT = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - OUT25.xlsx', sheet_name='PBI')
df_NOV = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - NOV25.xlsx', sheet_name='PBI')
df_DEZ = pd.read_excel('/content/F 0576 - Diário Qualidade Soja AAR - DEZ25.xlsx', sheet_name='PBI')

# Lista com todos os DataFrames
lista_dfs = [
    df_JAN, df_FEV, df_MAR, df_ABR,
    df_MAI, df_JUN, df_JUL, df_AGO,
    df_SET, df_OUT, df_NOV, df_DEZ
]

# Loop para padronizar todos de uma vez
for i, df in enumerate(lista_dfs):
    df = df.loc[:, ~df.columns.str.contains('^Unnamed', na=False)]
    df = df.set_index('DATA').transpose()
    df.index = pd.to_datetime(df.index)
    lista_dfs[i] = df  # Atualiza na lista

# Padronizando colunas com base no primeiro DataFrame
colunas_padrao = lista_dfs[0].columns

for df in lista_dfs:
    df.columns = colunas_padrao

# Concatenando tudo
df_unico = pd.concat(lista_dfs)

# Exportando arquivo final

df_unico.to_excel('df_unico.xlsx')

