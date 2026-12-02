import pandas as pd

#lendo a planilha do Excel
df=pd.read_csv('dados_alunos.csv')
#exibindo os dados na tela

print(df)  #Leitura da planilha do excel

#1. Visualisalizar as primeiras linhas 
#print(df.head()) #exibe as primeiras linhas 5 linhas do DataFrame

#2. Verificar o resumo estatístico(médias,mínimos,maxímas)
print(df.describe())

#3. Ver os tipos de dados e se há valores nulos
print(df.info())
#print(df.info())