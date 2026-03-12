import pandas as pd
import matplotlib.pyplot as plt
import openpyxl
from matplotlib.axes import Axes

ax: list[Axes] 

pd.options.display.float_format = '{:.2f}'.format
df = pd.read_excel("Dados/AdventureWorks.xlsx")
fig, ax = plt.subplots(1, 5, figsize =(16, 3))

df["Custo Total"] = df["Custo Unitário"].mul(df["Quantidade"])
df["Lucro"] = df["Valor Venda"] - df["Custo Total"]
df["Mes"] = df["Data Venda"].dt.month

roi_loja = df.groupby("ID Loja")[["Lucro", "Custo Total"]].sum().reset_index()
roi_loja["roi"] = (roi_loja["Lucro"] / roi_loja["Custo Total"]) * 100

roi_loja = roi_loja.sort_values("roi", ascending= False)

venda_sem = df[["Data Venda", "ID Loja", "Lucro"]]

venda_sem["semestre"] = (venda_sem["Data Venda"].dt.month -1) // 6 + 1

venda_sem.groupby("semestre")["Lucro"].sum()
venda_sem = venda_sem.sort_values("Lucro", ascending=False)
cresc_mens = df.groupby(['Mes', 'ID Loja'])['Quantidade'].sum().reset_index()
cresc_mens = cresc_mens.sort_values(by=['ID Loja', 'Mes'])
#cresc_mens['Crescimento (%)'] = cresc_mens.groupby('ID Loja')['No. Venda'].pct_change().mul(100)


#Gráfico, em linha, do crescimento mensal em vendas
cresc_mens.loc[cresc_mens['ID Loja'] == 199].plot.line(
    ax=ax[2],
    title = 'Crescimento mensal da melhor loja',
    marker = 'o',
    x = 'Mes',
    y= 'Quantidade'
)
ax[2].set_xlabel('Meses')
ax[2].set_ylabel('Quantidade de vendas')

roi_loja.plot.bar(ax=ax[3], x='ID Loja', y='roi')
ax[3].set_xlabel('Loja')
ax[3].set_ylabel('Roi (%)')

#Gráfico, em barra, de lucro por semestre.
venda_sem.groupby('semestre')['Lucro'].sum().plot.bar(ax=ax[4], title = 'Lucro por Semestre', x = 'semestre', y = 'Lucro')
ax[4].set_xticks(range(0, 3))
ax[4].set_xlabel('Semestre')
ax[4].set_ylabel('Lucro(Milhão)')


#Gráfico, em barra horizontal, dos produtos mais vendidos. 
df.groupby('Produto')['Quantidade'].sum().plot.barh(ax=ax[0], title = 'Produtos  mais vendidos')
ax[0].set_ylabel('Produtos')
ax[0].set_xlabel('Quantidade')

#Gráfico, em barra, das cores mais vendidas.
df.groupby("Cor")['Quantidade'].sum().plot.bar(ax=ax[1], title = 'Quantidade de vendas por Cor')
ax[1].set_xlabel ('Cores')
ax[1].set_ylabel('Quantidade')

plt.tight_layout()
plt.show()

