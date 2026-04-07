import pandas as pd
import numpy as np

df = pd.read_csv('../data/sp_traffic_congestions.csv', encoding='latin1' )

# remover coluna inútil
df = df.drop(columns=['Unnamed: 0'])
# converter datas
df['data'] = pd.to_datetime(df['day'])
df['hora'] = pd.to_datetime(df['hour'], format='%H:%M:%S').dt.hour
#
df['dia_semana'] = df['data'].dt.day_name()
df['fim_semana'] = df['dia_semana'].isin(['Saturday', 'Sunday'])

# Traduzir
mapeamento = {
    'north': 'Norte',
    'south': 'Sul',
    'east': 'Leste',
    'west': 'Oeste',
    'center': 'Centro'
}

df['region'] = df['region'].map(mapeamento)
#df['region'].unique()

mapeamento2 = {
'Sunday': 'Domingo', 
'Monday': 'Segunda-feira', 
'Tuesday': 'Terça-feira', 
'Wednesday': 'Quarta-feira', 
'Thursday': 'Quinta-feira', 
'Friday': 'Sexta-feira', 
'Saturday':'Sabado'
}
df['dia_semana'] = df['dia_semana'].map(mapeamento2)

df.to_csv("data/sp_traffic_congestions_powerbi.csv", index=False)
