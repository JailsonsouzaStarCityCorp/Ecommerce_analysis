import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime, date
import warnings
warnings.filterwarnings('ignore')

# Configuração do estilo dos gráficos
plt.style.use('seaborn-v0_8')
sns.set_palette("Set2")

print("💰 INICIANDO ANÁLISE DE INDICADORES FINANCEIROS")
print("="*60)

# Carregar dados financeiros (simulando dados baseados no notebook)
print("📊 Carregando dados financeiros...")

# Criar dados de exemplo baseados na estrutura do notebook
data_financeiro = {
    'nr_prestacao': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    'tipo': ['Entrada', 'Prestação Básica', 'Prestação Básica', 'Prestação Básica', 
             'Prestação Básica', 'Prestação Básica', 'Prestação Básica', 'Prestação Básica',
             'Prestação Básica', 'Prestação Básica', 'Prestação Básica', 'Prestação Básica'],
    'valor_originario': [494.73, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04],
    'valor_principal': [0, 171.99, 171.99, 171.99, 171.99, 171.99, 171.99, 171.99, 171.99, 171.99, 171.99, 171.99],
    'valor_multa': [0, 34.39, 34.39, 34.39, 34.39, 34.39, 34.39, 34.39, 34.39, 34.39, 34.39, 34.39],
    'valor_juros': [0, 82.72, 82.72, 82.72, 82.72, 82.72, 82.72, 82.72, 82.72, 82.72, 82.72, 82.72],
    'valor_encargos': [0, 28.91, 28.91, 28.91, 28.91, 28.91, 28.91, 28.91, 28.91, 28.91, 28.91, 28.91],
    'valor_saldo_devedor': [0, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04, 318.04],
    'data_vencimento': ['31/10/2025', '28/11/2025', '30/12/2025', '30/01/2026', '27/02/2026', 
                        '30/03/2026', '30/04/2026', '30/05/2026', '30/06/2026', '30/07/2026', 
                        '30/08/2026', '30/09/2026'],
    'situacao': ['Quitada', 'A vencer', 'A vencer', 'A vencer', 'A vencer', 'A vencer', 
                 'A vencer', 'A vencer', 'A vencer', 'A vencer', 'A vencer', 'A vencer']
}

df_financeiro = pd.DataFrame(data_financeiro)

# Converter data de vencimento
df_financeiro['data_vencimento'] = pd.to_datetime(df_financeiro['data_vencimento'], format='%d/%m/%Y')

# Calcular dias para vencer
hoje = date.today()
df_financeiro['dias_para_vencer'] = (df_financeiro['data_vencimento'] - pd.Timestamp(hoje)).dt.days

print(f"✅ Dados carregados: {len(df_financeiro)} prestações")
print(f"📅 Período: {df_financeiro['data_vencimento'].min().strftime('%d/%m/%Y')} a {df_financeiro['data_vencimento'].max().strftime('%d/%m/%Y')}")

# Análise exploratória
print("\n📊 ANÁLISE EXPLORATÓRIA")
print("="*40)

# Resumo por situação
situacao_resumo = df_financeiro.groupby('situacao').agg({
    'valor_saldo_devedor': ['count', 'sum', 'mean'],
    'dias_para_vencer': ['min', 'max', 'mean']
}).round(2)

print("\n📋 Resumo por Situação:")
print(situacao_resumo)

# Indicadores financeiros principais
print("\n💰 INDICADORES FINANCEIROS PRINCIPAIS")
print("="*50)

# Calcular indicadores
total_quitado = df_financeiro[df_financeiro['situacao'] == 'Quitada']['valor_saldo_devedor'].sum()
total_a_vencer = df_financeiro[df_financeiro['situacao'] == 'A vencer']['valor_saldo_devedor'].sum()
total_geral = df_financeiro['valor_saldo_devedor'].sum()
prestacoes_quitadas = len(df_financeiro[df_financeiro['situacao'] == 'Quitada'])
prestacoes_a_vencer = len(df_financeiro[df_financeiro['situacao'] == 'A vencer'])

print(f"💳 VALOR TOTAL QUITADO: R$ {total_quitado:,.2f}")
print(f"⏰ VALOR A VENCER: R$ {total_a_vencer:,.2f}")
print(f"📊 VALOR TOTAL GERAL: R$ {total_geral:,.2f}")
print(f"✅ PRESTAÇÕES QUITADAS: {prestacoes_quitadas}")
print(f"⏳ PRESTAÇÕES A VENCER: {prestacoes_a_vencer}")

# Análise de vencimentos
proximos_vencimentos = df_financeiro[df_financeiro['situacao'] == 'A vencer'].nsmallest(3, 'dias_para_vencer')
print(f"\n📅 PRÓXIMOS VENCIMENTOS:")
for idx, row in proximos_vencimentos.iterrows():
    print(f"   • {row['data_vencimento'].strftime('%d/%m/%Y')} - R$ {row['valor_saldo_devedor']:,.2f} ({row['dias_para_vencer']} dias)")

# Criar visualizações
print("\n🎨 Criando visualizações...")

# 1. Dashboard Financeiro Principal
fig, axes = plt.subplots(2, 3, figsize=(20, 12))
fig.suptitle('💰 Dashboard Financeiro - Análise de Prestações', fontsize=20, fontweight='bold')

# 1.1 Distribuição por Situação (Pizza)
situacao_counts = df_financeiro['situacao'].value_counts()
axes[0,0].pie(situacao_counts.values, labels=situacao_counts.index, autopct='%1.1f%%', 
              colors=['#ff9999', '#66b3ff'], startangle=90)
axes[0,0].set_title('Distribuição por Situação', fontsize=14, fontweight='bold')

# 1.2 Valores por Situação (Barras)
situacao_valores = df_financeiro.groupby('situacao')['valor_saldo_devedor'].sum()
axes[0,1].bar(situacao_valores.index, situacao_valores.values, color=['#ff9999', '#66b3ff'])
axes[0,1].set_title('Valores por Situação', fontsize=14, fontweight='bold')
axes[0,1].set_ylabel('Valor (R$)')
for i, v in enumerate(situacao_valores.values):
    axes[0,1].text(i, v + 50, f'R$ {v:,.0f}', ha='center', va='bottom')

# 1.3 Cronograma de Vencimentos
vencimentos = df_financeiro[df_financeiro['situacao'] == 'A vencer'].sort_values('data_vencimento')
axes[0,2].bar(range(len(vencimentos)), vencimentos['valor_saldo_devedor'], 
              color='lightblue', edgecolor='navy', alpha=0.7)
axes[0,2].set_title('Cronograma de Vencimentos', fontsize=14, fontweight='bold')
axes[0,2].set_xlabel('Prestação')
axes[0,2].set_ylabel('Valor (R$)')
axes[0,2].set_xticks(range(0, len(vencimentos), 2))
axes[0,2].set_xticklabels([f'P{i+1}' for i in range(0, len(vencimentos), 2)])

# 1.4 Distribuição de Valores
axes[1,0].hist(df_financeiro['valor_saldo_devedor'], bins=8, alpha=0.7, 
               color='lightgreen', edgecolor='black')
axes[1,0].set_title('Distribuição de Valores', fontsize=14, fontweight='bold')
axes[1,0].set_xlabel('Valor (R$)')
axes[1,0].set_ylabel('Frequência')

# 1.5 Dias para Vencimento
dias_vencimento = df_financeiro[df_financeiro['situacao'] == 'A vencer']['dias_para_vencer']
axes[1,1].bar(range(len(dias_vencimento)), dias_vencimento.values, 
              color='orange', alpha=0.7)
axes[1,1].set_title('Dias para Vencimento', fontsize=14, fontweight='bold')
axes[1,1].set_xlabel('Prestação')
axes[1,1].set_ylabel('Dias')
axes[1,1].axhline(y=30, color='red', linestyle='--', alpha=0.7, label='30 dias')
axes[1,1].axhline(y=60, color='yellow', linestyle='--', alpha=0.7, label='60 dias')
axes[1,1].legend()

# 1.6 Composição dos Valores
valores_composicao = df_financeiro[['valor_principal', 'valor_multa', 'valor_juros', 'valor_encargos']].mean()
axes[1,2].bar(['Principal', 'Multa', 'Juros', 'Encargos'], valores_composicao.values,
              color=['#90EE90', '#FFB6C1', '#FFA07A', '#DDA0DD'])
axes[1,2].set_title('Composição Média dos Valores', fontsize=14, fontweight='bold')
axes[1,2].set_ylabel('Valor (R$)')
axes[1,2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

# 2. Análise de Fluxo de Caixa
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle('📈 Análise de Fluxo de Caixa', fontsize=18, fontweight='bold')

# 2.1 Projeção de Pagamentos
vencimentos_proj = df_financeiro[df_financeiro['situacao'] == 'A vencer'].copy()
vencimentos_proj['mes_vencimento'] = vencimentos_proj['data_vencimento'].dt.to_period('M')
pagamentos_mensais = vencimentos_proj.groupby('mes_vencimento')['valor_saldo_devedor'].sum()

axes[0].bar(range(len(pagamentos_mensais)), pagamentos_mensais.values, 
            color='steelblue', alpha=0.7)
axes[0].set_title('Projeção de Pagamentos Mensais', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Mês')
axes[0].set_ylabel('Valor (R$)')
axes[0].set_xticks(range(len(pagamentos_mensais)))
axes[0].set_xticklabels([str(period) for period in pagamentos_mensais.index], rotation=45)

# 2.2 Acumulado de Pagamentos
pagamentos_acumulados = pagamentos_mensais.cumsum()
axes[1].plot(range(len(pagamentos_acumulados)), pagamentos_acumulados.values, 
             marker='o', linewidth=2, markersize=8, color='darkgreen')
axes[1].set_title('Valor Acumulado a Pagar', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Mês')
axes[1].set_ylabel('Valor Acumulado (R$)')
axes[1].set_xticks(range(len(pagamentos_acumulados)))
axes[1].set_xticklabels([str(period) for period in pagamentos_acumulados.index], rotation=45)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# 3. Indicadores de Performance Financeira
print("\n📊 INDICADORES DE PERFORMANCE FINANCEIRA")
print("="*50)

# Calcular indicadores avançados
percentual_quitado = (total_quitado / total_geral * 100) if total_geral > 0 else 0
percentual_a_vencer = (total_a_vencer / total_geral * 100) if total_geral > 0 else 0
valor_medio_prestacao = df_financeiro['valor_saldo_devedor'].mean()
dias_medio_vencimento = df_financeiro[df_financeiro['situacao'] == 'A vencer']['dias_para_vencer'].mean()

print(f"📈 PERCENTUAL QUITADO: {percentual_quitado:.1f}%")
print(f"⏰ PERCENTUAL A VENCER: {percentual_a_vencer:.1f}%")
print(f"💰 VALOR MÉDIO POR PRESTAÇÃO: R$ {valor_medio_prestacao:,.2f}")
print(f"📅 DIAS MÉDIOS PARA VENCIMENTO: {dias_medio_vencimento:.0f} dias")

# Análise de risco
prestacoes_proximas = len(df_financeiro[(df_financeiro['situacao'] == 'A vencer') & 
                                       (df_financeiro['dias_para_vencer'] <= 30)])
prestacoes_mediano_prazo = len(df_financeiro[(df_financeiro['situacao'] == 'A vencer') & 
                                           (df_financeiro['dias_para_vencer'] > 30) & 
                                           (df_financeiro['dias_para_vencer'] <= 90)])

print(f"\n⚠️  ANÁLISE DE RISCO:")
print(f"   • Prestações próximas (≤30 dias): {prestacoes_proximas}")
print(f"   • Prestações médio prazo (31-90 dias): {prestacoes_mediano_prazo}")

# Recomendações
print("\n💡 RECOMENDAÇÕES FINANCEIRAS")
print("="*40)

if prestacoes_proximas > 0:
    print("🔴 URGENTE: Há prestações vencendo em até 30 dias")
    print("   • Organize o fluxo de caixa para os próximos pagamentos")
    print("   • Considere antecipar pagamentos se houver desconto")

if percentual_a_vencer > 70:
    print("🟡 ATENÇÃO: Mais de 70% do valor ainda está a vencer")
    print("   • Monitore o fluxo de caixa mensal")
    print("   • Considere estratégias de antecipação se possível")

if dias_medio_vencimento < 60:
    print("🟠 ALERTA: Vencimentos concentrados em curto prazo")
    print("   • Revise o planejamento financeiro")
    print("   • Considere renegociação se necessário")

print("\n✅ Análise financeira completa finalizada!")
print("📊 Indicadores calculados e visualizações criadas com sucesso!")
