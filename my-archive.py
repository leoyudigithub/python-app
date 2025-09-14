import pandas as pd


#ler tabela com o pandas
tabela_vendas = pd.read_excel('Vendas.xlsx')



pd.set_option('display.max_columns', None)

# faturamento por loja: mostrar as duas colunas apenas da tabela, agrupar pelas lojas, e somar as demais colunas
faturamento = tabela_vendas[['ID Loja', 'Valor Final']].groupby('ID Loja').sum()
print(faturamento)


print('-' * 50)

# quantidade de produtos vendido por loja:
quantidade = tabela_vendas[['ID Loja', 'Quantidade']].groupby('ID Loja').sum()

print (quantidade)

print('-' * 50)

# ticket médio por produto em cada loja

ticket_medio = (faturamento['Valor Final'] / quantidade['Quantidade']).to_frame()
print (ticket_medio)


# enviar email com relatório 

