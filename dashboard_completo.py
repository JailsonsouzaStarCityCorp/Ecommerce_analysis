import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime, date
import warnings
warnings.filterwarnings('ignore')

# Configuração do estilo
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

print("🚀 CRIANDO DASHBOARD COMPLETO - SHOPEE + FINANCEIRO")
print("="*60)

# 1. CARREGAR DADOS DO SHOPEE
print("📊 Carregando dados do Shopee...")
try:
    df_shopee = pd.read_csv(r'c:\Users\DJ City\Documents\Aanlise_e_indefifcaçao dados\Dados+Gerais+de+Anúncios+Shopee-22_07_2025-22_10_2025.csv', 
                            skiprows=7, encoding='utf-8')
    df_shopee = df_shopee.dropna(how='all')
    
    # Converter colunas numéricas
    numeric_columns = ['Impressões', 'Cliques', 'CTR', 'Conversões', 'Conversões Diretas', 
                       'Taxa de Conversão', 'Taxa de Conversão Direta', 'Custo por Conversão',
                       'Custo por Conversão Direta', 'Itens Vendidos', 'Itens Vendidos Diretos',
                       'GMV', 'Receita direta', 'Despesas', 'ROAS', 'ROAS Direto', 'ACOS', 'ACOS Direto']
    
    for col in numeric_columns:
        if col in df_shopee.columns:
            df_shopee[col] = pd.to_numeric(df_shopee[col].astype(str).str.replace('%', '').str.replace(',', '.'), errors='coerce')
    
    df_shopee['Data de Início'] = pd.to_datetime(df_shopee['Data de Início'], errors='coerce')
    print(f"✅ Dados Shopee carregados: {len(df_shopee)} anúncios")
except Exception as e:
    print(f"⚠️  Erro ao carregar dados Shopee: {e}")
    df_shopee = pd.DataFrame()

# 2. CARREGAR DADOS FINANCEIROS
print("💰 Carregando dados financeiros...")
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
    'situacao': ['Quitada', 'A vencer', 'A vencer', 'A vencer', 'A vencer', 'A vencer', 'A vencer', 
                 'A vencer', 'A vencer', 'A vencer', 'A vencer', 'A vencer']
}

df_financeiro = pd.DataFrame(data_financeiro)
df_financeiro['data_vencimento'] = pd.to_datetime(df_financeiro['data_vencimento'], format='%d/%m/%Y')
hoje = date.today()
df_financeiro['dias_para_vencer'] = (df_financeiro['data_vencimento'] - pd.Timestamp(hoje)).dt.days

print(f"✅ Dados financeiros carregados: {len(df_financeiro)} prestações")

# 3. CALCULAR KPIs PRINCIPAIS
print("\n📊 CALCULANDO KPIs PRINCIPAIS")
print("="*40)

# KPIs Shopee
if not df_shopee.empty:
    shopee_receita = df_shopee['Receita direta'].sum()
    shopee_despesas = df_shopee['Despesas'].sum()
    shopee_lucro = shopee_receita - shopee_despesas
    shopee_roi = (shopee_lucro / shopee_despesas * 100) if shopee_despesas > 0 else 0
    shopee_roas_medio = df_shopee['ROAS'].mean()
    shopee_ctr_medio = df_shopee['CTR'].mean()
else:
    shopee_receita = shopee_despesas = shopee_lucro = shopee_roi = shopee_roas_medio = shopee_ctr_medio = 0

# KPIs Financeiros
financeiro_quitado = df_financeiro[df_financeiro['situacao'] == 'Quitada']['valor_saldo_devedor'].sum()
financeiro_a_vencer = df_financeiro[df_financeiro['situacao'] == 'A vencer']['valor_saldo_devedor'].sum()
financeiro_total = df_financeiro['valor_saldo_devedor'].sum()

# 4. DASHBOARD PRINCIPAL
print("\n🎨 Criando Dashboard Principal...")

fig = plt.figure(figsize=(24, 16))
fig.suptitle('📊 DASHBOARD COMPLETO - SHOPEE + FINANCEIRO', fontsize=24, fontweight='bold', y=0.98)

# Layout do dashboard
gs = fig.add_gridspec(4, 6, hspace=0.3, wspace=0.3)

# 4.1 KPIs Principais (Topo)
ax_kpis = fig.add_subplot(gs[0, :])
ax_kpis.axis('off')

# Criar cards de KPI
kpi_data = [
    ("💰 Receita Shopee", f"R$ {shopee_receita:,.2f}", "#2ECC71"),
    ("💸 Despesas Shopee", f"R$ {shopee_despesas:,.2f}", "#E74C3C"),
    ("📈 Lucro Shopee", f"R$ {shopee_lucro:,.2f}", "#F39C12"),
    ("🎯 ROI Shopee", f"{shopee_roi:.1f}%", "#9B59B6"),
    ("💳 Total Quitado", f"R$ {financeiro_quitado:,.2f}", "#3498DB"),
    ("⏰ A Vencer", f"R$ {financeiro_a_vencer:,.2f}", "#E67E22")
]

# Posicionar cards
for i, (title, value, color) in enumerate(kpi_data):
    x = i * 0.16 + 0.05
    ax_kpis.add_patch(plt.Rectangle((x, 0.1), 0.14, 0.8, facecolor=color, alpha=0.2, edgecolor=color, linewidth=2))
    ax_kpis.text(x + 0.07, 0.6, title, ha='center', va='center', fontsize=12, fontweight='bold')
    ax_kpis.text(x + 0.07, 0.4, value, ha='center', va='center', fontsize=14, fontweight='bold', color=color)

# 4.2 Performance Shopee
if not df_shopee.empty:
    # Status dos Anúncios
    ax1 = fig.add_subplot(gs[1, 0])
    status_counts = df_shopee['Status'].value_counts()
    ax1.pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%', startangle=90)
    ax1.set_title('Status Anúncios', fontweight='bold')
    
    # CTR por Status
    ax2 = fig.add_subplot(gs[1, 1])
    ctr_data = df_shopee.groupby('Status')['CTR'].mean()
    ax2.bar(ctr_data.index, ctr_data.values, color=['#ff6b6b', '#4ecdc4'])
    ax2.set_title('CTR por Status', fontweight='bold')
    ax2.set_ylabel('CTR (%)')
    ax2.tick_params(axis='x', rotation=45)
    
    # ROAS por Status
    ax3 = fig.add_subplot(gs[1, 2])
    roas_data = df_shopee.groupby('Status')['ROAS'].mean()
    ax3.bar(roas_data.index, roas_data.values, color=['#96ceb4', '#feca57'])
    ax3.set_title('ROAS por Status', fontweight='bold')
    ax3.set_ylabel('ROAS')
    ax3.tick_params(axis='x', rotation=45)
    
    # Top Anúncios por ROAS
    ax4 = fig.add_subplot(gs[1, 3:])
    top_ads = df_shopee.nlargest(5, 'ROAS')[['Nome do Anúncio', 'ROAS']]
    y_pos = np.arange(len(top_ads))
    ax4.barh(y_pos, top_ads['ROAS'], color='lightcoral')
    ax4.set_yticks(y_pos)
    ax4.set_yticklabels([name[:40] + '...' if len(name) > 40 else name for name in top_ads['Nome do Anúncio']])
    ax4.set_title('Top 5 Anúncios por ROAS', fontweight='bold')
    ax4.set_xlabel('ROAS')

# 4.3 Análise Financeira
# Distribuição por Situação
ax5 = fig.add_subplot(gs[2, 0])
situacao_counts = df_financeiro['situacao'].value_counts()
ax5.pie(situacao_counts.values, labels=situacao_counts.index, autopct='%1.1f%%', 
        colors=['#ff9999', '#66b3ff'], startangle=90)
ax5.set_title('Situação Prestações', fontweight='bold')

# Valores por Situação
ax6 = fig.add_subplot(gs[2, 1])
situacao_valores = df_financeiro.groupby('situacao')['valor_saldo_devedor'].sum()
ax6.bar(situacao_valores.index, situacao_valores.values, color=['#ff9999', '#66b3ff'])
ax6.set_title('Valores por Situação', fontweight='bold')
ax6.set_ylabel('Valor (R$)')
for i, v in enumerate(situacao_valores.values):
    ax6.text(i, v + 50, f'R$ {v:,.0f}', ha='center', va='bottom')

# Cronograma de Vencimentos
ax7 = fig.add_subplot(gs[2, 2:4])
vencimentos = df_financeiro[df_financeiro['situacao'] == 'A vencer'].sort_values('data_vencimento')
ax7.bar(range(len(vencimentos)), vencimentos['valor_saldo_devedor'], 
        color='lightblue', edgecolor='navy', alpha=0.7)
ax7.set_title('Cronograma de Vencimentos', fontweight='bold')
ax7.set_xlabel('Prestação')
ax7.set_ylabel('Valor (R$)')
ax7.set_xticks(range(0, len(vencimentos), 2))
ax7.set_xticklabels([f'P{i+1}' for i in range(0, len(vencimentos), 2)])

# Dias para Vencimento
ax8 = fig.add_subplot(gs[2, 4:])
dias_vencimento = df_financeiro[df_financeiro['situacao'] == 'A vencer']['dias_para_vencer']
ax8.bar(range(len(dias_vencimento)), dias_vencimento.values, color='orange', alpha=0.7)
ax8.set_title('Dias para Vencimento', fontweight='bold')
ax8.set_xlabel('Prestação')
ax8.set_ylabel('Dias')
ax8.axhline(y=30, color='red', linestyle='--', alpha=0.7, label='30 dias')
ax8.axhline(y=60, color='yellow', linestyle='--', alpha=0.7, label='60 dias')
ax8.legend()

# 4.4 Análise Comparativa e Projeções
# Comparação Receita vs Despesas
ax9 = fig.add_subplot(gs[3, 0:2])
categories = ['Shopee Receita', 'Shopee Despesas', 'Financeiro Quitado', 'Financeiro A Vencer']
values = [shopee_receita, shopee_despesas, financeiro_quitado, financeiro_a_vencer]
colors = ['#2ECC71', '#E74C3C', '#3498DB', '#E67E22']
bars = ax9.bar(categories, values, color=colors, alpha=0.7)
ax9.set_title('Comparação Receita vs Despesas', fontweight='bold')
ax9.set_ylabel('Valor (R$)')
ax9.tick_params(axis='x', rotation=45)
for bar, value in zip(bars, values):
    ax9.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(values)*0.01, 
             f'R$ {value:,.0f}', ha='center', va='bottom')

# Projeção de Fluxo de Caixa
ax10 = fig.add_subplot(gs[3, 2:4])
vencimentos_proj = df_financeiro[df_financeiro['situacao'] == 'A vencer'].copy()
vencimentos_proj['mes_vencimento'] = vencimentos_proj['data_vencimento'].dt.to_period('M')
pagamentos_mensais = vencimentos_proj.groupby('mes_vencimento')['valor_saldo_devedor'].sum()
ax10.bar(range(len(pagamentos_mensais)), pagamentos_mensais.values, color='steelblue', alpha=0.7)
ax10.set_title('Projeção Pagamentos Mensais', fontweight='bold')
ax10.set_xlabel('Mês')
ax10.set_ylabel('Valor (R$)')
ax10.set_xticks(range(len(pagamentos_mensais)))
ax10.set_xticklabels([str(period) for period in pagamentos_mensais.index], rotation=45)

# Indicadores de Performance
ax11 = fig.add_subplot(gs[3, 4:])
indicadores = ['ROAS Médio', 'CTR Médio', 'ROI Shopee', '% Quitado']
valores_indicadores = [shopee_roas_medio, shopee_ctr_medio, shopee_roi, 
                       (financeiro_quitado/financeiro_total*100) if financeiro_total > 0 else 0]
ax11.bar(indicadores, valores_indicadores, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
ax11.set_title('Indicadores de Performance', fontweight='bold')
ax11.set_ylabel('Valor')
ax11.tick_params(axis='x', rotation=45)
for i, v in enumerate(valores_indicadores):
    ax11.text(i, v + max(valores_indicadores)*0.01, f'{v:.1f}', ha='center', va='bottom')

plt.tight_layout()
plt.show()

# 5. RELATÓRIO EXECUTIVO
print("\n📋 RELATÓRIO EXECUTIVO")
print("="*50)

print(f"\n🛒 PERFORMANCE SHOPEE:")
print(f"   • Receita Total: R$ {shopee_receita:,.2f}")
print(f"   • Despesas Total: R$ {shopee_despesas:,.2f}")
print(f"   • Lucro Líquido: R$ {shopee_lucro:,.2f}")
print(f"   • ROI: {shopee_roi:.1f}%")
print(f"   • ROAS Médio: {shopee_roas_medio:.2f}")
print(f"   • CTR Médio: {shopee_ctr_medio:.2f}%")

print(f"\n💰 SITUAÇÃO FINANCEIRA:")
print(f"   • Total Quitado: R$ {financeiro_quitado:,.2f}")
print(f"   • Total a Vencer: R$ {financeiro_a_vencer:,.2f}")
print(f"   • Percentual Quitado: {(financeiro_quitado/financeiro_total*100):.1f}%")

print(f"\n🎯 RECOMENDAÇÕES ESTRATÉGICAS:")
if shopee_roi > 0:
    print("   ✅ Performance positiva no Shopee - continue investindo")
else:
    print("   ⚠️  ROI negativo - revise estratégia de anúncios")

if financeiro_a_vencer > shopee_lucro:
    print("   🔴 Atenção: Valor a vencer maior que lucro do Shopee")
    print("   💡 Considere aumentar investimento em anúncios ou renegociar prestações")

if shopee_roas_medio > 2:
    print("   🚀 Excelente ROAS - considere aumentar orçamento de anúncios")
elif shopee_roas_medio < 1:
    print("   📉 ROAS baixo - otimize anúncios ou pause campanhas ineficientes")

print(f"\n📊 PRÓXIMOS PASSOS SUGERIDOS:")
print("   1. Monitorar performance diária dos anúncios")
print("   2. Ajustar lances baseado no ROAS")
print("   3. Planejar fluxo de caixa para prestações")
print("   4. Considerar antecipação de pagamentos se houver desconto")
print("   5. Diversificar canais de marketing além do Shopee")

print("\n✅ Dashboard completo criado com sucesso!")
print("📈 Análise integrada Shopee + Financeiro finalizada!")
