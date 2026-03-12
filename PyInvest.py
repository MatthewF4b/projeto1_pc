import math as m
import random as r
import datetime as d
import statistics as s
import locale as l

l.setlocale(l.LC_ALL, 'pt_BR.UTF-8')

#entradas
capital_inicial = float(input('Valor da capital inicial: '))
aporte_mensal = float(input('Valor do aporte mensal: '))
meses = int(input('Prazo (em meses): ')) 
cdi_anual = float(input('CDI anual (%): '))/100
perc_cdb = float(input('Percentual do CDI - CDB (%): '))/100
perc_lci = float(input('Percentual do CDI - LCI (%): '))/100
taxa_fii = float(input('Rentabilidade do FII (%): '))/100
meta = float(input('Meta financeira (R$): '))

#processamento - conversao CDI
cdi_mensal = m.pow((1+cdi_anual), 1/12) - 1

#total investido
total_investido = capital_inicial + (aporte_mensal * meses)

#CDB
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb =(capital_inicial * m.pow((1+taxa_cdb),meses)) + (aporte_mensal * meses)
lucro_cdb = montante_cdb - total_investido
montante_cdb_liquido = total_investido + (lucro_cdb * 0.85)

#LCI
taxa_lci = cdi_mensal * perc_lci
montante_lci = (capital_inicial * m.pow((1+taxa_lci), meses)) + (aporte_mensal * meses)

#poupança
taxa_poupanca = 0.005
montante_poupanca = (capital_inicial * m.pow((1+taxa_poupanca), meses)) + (aporte_mensal * meses)








#saídas