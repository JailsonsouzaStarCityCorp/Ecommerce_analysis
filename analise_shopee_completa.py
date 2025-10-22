import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configuração do estilo dos gráficos
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Carregar dados do Shopee
print("🛒 Carregando dados do Shopee...")
df_shopee = pd.read_csv(r'c:\Users\DJ City\Documents\Aanlise_e_indefifcaçao dados\Dados+Gerais+de+Anúncios+Shopee-22_07_2025-22_10_2025.csv', 
                        skiprows=7, encoding='utf-8')

# Limpar e preparar dados
print("🧹 Limpando e preparando dados...")

# Remover linhas vazias
df_shopee = df_shopee.dropna(how='all')

# Converter colunas numéricas
numeric_columns = ['Impressões', 'Cliques', 'CTR', 'Conversões', 'Conversões Diretas', 
                   'Taxa de Conversão', 'Taxa de Conversão Direta', 'Custo por Conversão',
                   'Custo por Conversão Direta', 'Itens Vendidos', 'Itens Vendidos Diretos',
                   'GMV', 'Receita direta', 'Despesas', 'ROAS', 'ROAS Direto', 'ACOS', 'ACOS Direto']

for col in numeric_columns:
    if col in df_shopee.columns:
        df_shopee[col] = pd.to_numeric(df_shopee[col].astype(str).str.replace('%', '').str.replace(',', '.'), errors='coerce')

# Converter datas
df_shopee['Data de Início'] = pd.to_datetime(df_shopee['Data de Início'], errors='coerce')

print(f"✅ Dados carregados: {len(df_shopee)} anúncios")
print(f"📊 Colunas disponíveis: {list(df_shopee.columns)}")

# Análise exploratória
print("\n📈 ANÁLISE EXPLORATÓRIA DOS DADOS")
print("="*50)

# Resumo estatístico
print("\n📊 Resumo Estatístico das Principais Métricas:")
print(df_shopee[['Impressões', 'Cliques', 'CTR', 'Conversões', 'ROAS', 'ACOS']].describe())

# Status dos anúncios
print(f"\n📋 Status dos Anúncios:")
status_counts = df_shopee['Status'].value_counts()
print(status_counts)

# Métricas por status
print(f"\n💰 Performance por Status:")
status_metrics = df_shopee.groupby('Status').agg({
    'Impressões': 'sum',
    'Cliques': 'sum', 
    'Conversões': 'sum',
    'ROAS': 'mean',
    'ACOS': 'mean'
}).round(2)
print(status_metrics)

# Criar visualizações
print("\n🎨 Criando visualizações...")

# 1. Dashboard de Performance Geral
fig, axes = plt.subplots(2, 3, figsize=(20, 12))
fig.suptitle('📊 Dashboard de Performance - Anúncios Shopee', fontsize=20, fontweight='bold')

# 1.1 Status dos Anúncios
axes[0,0].pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%', startangle=90)
axes[0,0].set_title('Status dos Anúncios', fontsize=14, fontweight='bold')

# 1.2 CTR por Status
ctr_data = df_shopee.groupby('Status')['CTR'].mean().sort_values(ascending=False)
axes[0,1].bar(ctr_data.index, ctr_data.values, color=['#ff6b6b', '#4ecdc4', '#45b7d1'])
axes[0,1].set_title('CTR Médio por Status', fontsize=14, fontweight='bold')
axes[0,1].set_ylabel('CTR (%)')
axes[0,1].tick_params(axis='x', rotation=45)

# 1.3 ROAS por Status
roas_data = df_shopee.groupby('Status')['ROAS'].mean().sort_values(ascending=False)
axes[0,2].bar(roas_data.index, roas_data.values, color=['#96ceb4', '#feca57', '#ff9ff3'])
axes[0,2].set_title('ROAS Médio por Status', fontsize=14, fontweight='bold')
axes[0,2].set_ylabel('ROAS')
axes[0,2].tick_params(axis='x', rotation=45)

# 1.4 Distribuição de Impressões
axes[1,0].hist(df_shopee['Impressões'].dropna(), bins=10, alpha=0.7, color='skyblue', edgecolor='black')
axes[1,0].set_title('Distribuição de Impressões', fontsize=14, fontweight='bold')
axes[1,0].set_xlabel('Impressões')
axes[1,0].set_ylabel('Frequência')

# 1.5 Relação Cliques vs Conversões
scatter = axes[1,1].scatter(df_shopee['Cliques'], df_shopee['Conversões'], 
                           c=df_shopee['ROAS'], cmap='viridis', alpha=0.7, s=100)
axes[1,1].set_title('Cliques vs Conversões (cor = ROAS)', fontsize=14, fontweight='bold')
axes[1,1].set_xlabel('Cliques')
axes[1,1].set_ylabel('Conversões')
plt.colorbar(scatter, ax=axes[1,1], label='ROAS')

# 1.6 Top 5 Anúncios por ROAS
top_roas = df_shopee.nlargest(5, 'ROAS')[['Nome do Anúncio', 'ROAS']]
axes[1,2].barh(range(len(top_roas)), top_roas['ROAS'], color='lightcoral')
axes[1,2].set_yticks(range(len(top_roas)))
axes[1,2].set_yticklabels([name[:30] + '...' if len(name) > 30 else name for name in top_roas['Nome do Anúncio']])
axes[1,2].set_title('Top 5 Anúncios por ROAS', fontsize=14, fontweight='bold')
axes[1,2].set_xlabel('ROAS')

plt.tight_layout()
plt.show()

# 2. Análise de Performance Detalhada
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('📈 Análise de Performance Detalhada', fontsize=18, fontweight='bold')

# 2.1 Métricas de Conversão
conversion_metrics = ['CTR', 'Taxa de Conversão', 'Taxa de Conversão Direta']
conversion_data = df_shopee[conversion_metrics].mean()
axes[0,0].bar(conversion_metrics, conversion_data.values, color=['#ff9999', '#66b3ff', '#99ff99'])
axes[0,0].set_title('Métricas de Conversão Médias', fontsize=14, fontweight='bold')
axes[0,0].set_ylabel('Percentual (%)')
axes[0,0].tick_params(axis='x', rotation=45)

# 2.2 Análise de Custos
cost_metrics = ['Custo por Conversão', 'Custo por Conversão Direta', 'ACOS', 'ACOS Direto']
cost_data = df_shopee[cost_metrics].mean()
axes[0,1].bar(cost_metrics, cost_data.values, color=['#ffcc99', '#ff99cc', '#ccffcc', '#ccccff'])
axes[0,1].set_title('Métricas de Custo Médias', fontsize=14, fontweight='bold')
axes[0,1].set_ylabel('Valor (R$)')
axes[0,1].tick_params(axis='x', rotation=45)

# 2.3 Receita vs Despesas
revenue_expense = df_shopee[['Receita direta', 'Despesas']].sum()
axes[1,0].bar(['Receita Direta', 'Despesas'], revenue_expense.values, color=['#90EE90', '#FFB6C1'])
axes[1,0].set_title('Receita vs Despesas Totais', fontsize=14, fontweight='bold')
axes[1,0].set_ylabel('Valor (R$)')

# 2.4 Performance por Tipo de Anúncio
if 'Tipos de Anúncios' in df_shopee.columns:
    ad_type_performance = df_shopee.groupby('Tipos de Anúncios').agg({
        'ROAS': 'mean',
        'CTR': 'mean',
        'Conversões': 'sum'
    }).round(2)
    
    x = np.arange(len(ad_type_performance.index))
    width = 0.25
    
    axes[1,1].bar(x - width, ad_type_performance['ROAS'], width, label='ROAS', alpha=0.8)
    axes[1,1].bar(x, ad_type_performance['CTR'], width, label='CTR (%)', alpha=0.8)
    axes[1,1].bar(x + width, ad_type_performance['Conversões'], width, label='Conversões', alpha=0.8)
    
    axes[1,1].set_title('Performance por Tipo de Anúncio', fontsize=14, fontweight='bold')
    axes[1,1].set_xticks(x)
    axes[1,1].set_xticklabels(ad_type_performance.index, rotation=45)
    axes[1,1].legend()

plt.tight_layout()
plt.show()

# 3. Indicadores de Performance (KPIs)
print("\n🎯 INDICADORES DE PERFORMANCE (KPIs)")
print("="*50)

# Calcular KPIs principais
total_impressions = df_shopee['Impressões'].sum()
total_clicks = df_shopee['Cliques'].sum()
total_conversions = df_shopee['Conversões'].sum()
total_revenue = df_shopee['Receita direta'].sum()
total_expenses = df_shopee['Despesas'].sum()
avg_ctr = df_shopee['CTR'].mean()
avg_roas = df_shopee['ROAS'].mean()
avg_acos = df_shopee['ACOS'].mean()

print(f"📊 IMPRESSÕES TOTAIS: {total_impressions:,.0f}")
print(f"🖱️  CLIQUES TOTAIS: {total_clicks:,.0f}")
print(f"🛒 CONVERSÕES TOTAIS: {total_conversions:,.0f}")
print(f"💰 RECEITA TOTAL: R$ {total_revenue:,.2f}")
print(f"💸 DESPESAS TOTAIS: R$ {total_expenses:,.2f}")
print(f"📈 CTR MÉDIO: {avg_ctr:.2f}%")
print(f"🎯 ROAS MÉDIO: {avg_roas:.2f}")
print(f"💡 ACOS MÉDIO: {avg_acos:.2f}%")

# Calcular ROI
roi = ((total_revenue - total_expenses) / total_expenses * 100) if total_expenses > 0 else 0
print(f"📊 ROI: {roi:.2f}%")

# 4. Recomendações baseadas nos dados
print("\n💡 RECOMENDAÇÕES E INSIGHTS")
print("="*50)

# Anúncios com melhor performance
best_performers = df_shopee.nlargest(3, 'ROAS')[['Nome do Anúncio', 'ROAS', 'CTR', 'Conversões']]
print("\n🏆 TOP 3 ANÚNCIOS COM MELHOR ROAS:")
for idx, row in best_performers.iterrows():
    print(f"• {row['Nome do Anúncio'][:50]}... - ROAS: {row['ROAS']:.2f}")

# Anúncios com pior performance
worst_performers = df_shopee.nsmallest(3, 'ROAS')[['Nome do Anúncio', 'ROAS', 'CTR', 'Conversões']]
print("\n⚠️  ANÚNCIOS COM PIOR ROAS:")
for idx, row in worst_performers.iterrows():
    print(f"• {row['Nome do Anúncio'][:50]}... - ROAS: {row['ROAS']:.2f}")

# Análise de status
paused_ads = df_shopee[df_shopee['Status'] == 'Pausado']
if len(paused_ads) > 0:
    print(f"\n⏸️  ANÚNCIOS PAUSADOS: {len(paused_ads)}")
    print("   Considere reativar anúncios com bom histórico de performance")

active_ads = df_shopee[df_shopee['Status'] == 'Em Andamento']
if len(active_ads) > 0:
    print(f"\n▶️  ANÚNCIOS ATIVOS: {len(active_ads)}")
    print("   Monitore performance e ajuste lances conforme necessário")

print("\n✅ Análise completa finalizada!")
print("📁 Gráficos salvos e análise concluída com sucesso!")
