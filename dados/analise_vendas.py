"""Análise simples de vendas em Python, sem dependências."""
from statistics import mean

def resumo(vendas):
    if not vendas: return {"total":0,"media":0,"maior":0}
    return {"total":sum(vendas),"media":round(mean(vendas),2),"maior":max(vendas)}

if __name__=="__main__": print(resumo([45,49.9,29.9]))
