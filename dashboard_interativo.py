import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, date
import warnings
warnings.filterwarnings('ignore')

print("🚀 CRIANDO DASHBOARD INTERATIVO AVANÇADO")
print("="*60)

# 1. CARREGAR E PREPARAR DADOS
print("📊 Carregando e preparando dados...")

# Dados Shopee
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
    print(f"✅ Dados Shopee: {len(df_shopee)} anúncios")
except Exception as e:
    print(f"⚠️  Erro ao carregar Shopee: {e}")
    df_shopee = pd.DataFrame()

# Dados Financeiros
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

print(f"✅ Dados financeiros: {len(df_financeiro)} prestações")

# 2. CALCULAR KPIs
print("\n📊 Calculando KPIs...")

# KPIs Shopee
if not df_shopee.empty:
    shopee_receita = df_shopee['Receita direta'].sum()
    shopee_despesas = df_shopee['Despesas'].sum()
    shopee_lucro = shopee_receita - shopee_despesas
    shopee_roi = (shopee_lucro / shopee_despesas * 100) if shopee_despesas > 0 else 0
    shopee_roas_medio = df_shopee['ROAS'].mean()
    shopee_ctr_medio = df_shopee['CTR'].mean()
    shopee_conversoes = df_shopee['Conversões'].sum()
    shopee_impressoes = df_shopee['Impressões'].sum()
    shopee_cliques = df_shopee['Cliques'].sum()
else:
    shopee_receita = shopee_despesas = shopee_lucro = shopee_roi = 0
    shopee_roas_medio = shopee_ctr_medio = shopee_conversoes = shopee_impressoes = shopee_cliques = 0

# KPIs Financeiros
financeiro_quitado = df_financeiro[df_financeiro['situacao'] == 'Quitada']['valor_saldo_devedor'].sum()
financeiro_a_vencer = df_financeiro[df_financeiro['situacao'] == 'A vencer']['valor_saldo_devedor'].sum()
financeiro_total = df_financeiro['valor_saldo_devedor'].sum()
percentual_quitado = (financeiro_quitado/financeiro_total*100) if financeiro_total > 0 else 0

# 3. CRIAR DASHBOARD INTERATIVO
print("\n🎨 Criando dashboard interativo...")

# 3.1 Dashboard Principal com Subplots
fig = make_subplots(
    rows=4, cols=3,
    subplot_titles=('Status Anúncios', 'Performance por Status', 'Top Anúncios ROAS',
                    'Situação Prestações', 'Cronograma Vencimentos', 'Dias para Vencimento',
                    'Comparação Receita vs Despesas', 'Projeção Pagamentos', 'Indicadores Performance'),
    specs=[[{"type": "pie"}, {"type": "bar"}, {"type": "bar"}],
           [{"type": "pie"}, {"type": "bar"}, {"type": "bar"}],
           [{"type": "bar"}, {"type": "bar"}, {"type": "bar"}],
           [{"type": "bar"}, {"type": "bar"}, {"type": "bar"}]],
    vertical_spacing=0.08,
    horizontal_spacing=0.08
)

# 3.2 Gráficos Shopee
if not df_shopee.empty:
    # Status dos Anúncios
    status_counts = df_shopee['Status'].value_counts()
    fig.add_trace(
        go.Pie(labels=status_counts.index, values=status_counts.values, name="Status"),
        row=1, col=1
    )
    
    # CTR por Status
    ctr_data = df_shopee.groupby('Status')['CTR'].mean()
    fig.add_trace(
        go.Bar(x=ctr_data.index, y=ctr_data.values, name="CTR", marker_color='lightblue'),
        row=1, col=2
    )
    
    # Top Anúncios por ROAS
    top_ads = df_shopee.nlargest(5, 'ROAS')
    fig.add_trace(
        go.Bar(x=top_ads['ROAS'], y=[name[:30] + '...' if len(name) > 30 else name for name in top_ads['Nome do Anúncio']], 
               orientation='h', name="Top ROAS", marker_color='lightgreen'),
        row=1, col=3
    )

# 3.3 Gráficos Financeiros
# Situação das Prestações
situacao_counts = df_financeiro['situacao'].value_counts()
fig.add_trace(
    go.Pie(labels=situacao_counts.index, values=situacao_counts.values, name="Situação"),
    row=2, col=1
)

# Valores por Situação
situacao_valores = df_financeiro.groupby('situacao')['valor_saldo_devedor'].sum()
fig.add_trace(
    go.Bar(x=situacao_valores.index, y=situacao_valores.values, name="Valores", marker_color='lightcoral'),
    row=2, col=2
)

# Cronograma de Vencimentos
vencimentos = df_financeiro[df_financeiro['situacao'] == 'A vencer'].sort_values('data_vencimento')
fig.add_trace(
    go.Bar(x=[f'P{i+1}' for i in range(len(vencimentos))], y=vencimentos['valor_saldo_devedor'], 
           name="Vencimentos", marker_color='lightblue'),
    row=2, col=3
)

# Dias para Vencimento
dias_vencimento = df_financeiro[df_financeiro['situacao'] == 'A vencer']['dias_para_vencer']
fig.add_trace(
    go.Bar(x=[f'P{i+1}' for i in range(len(dias_vencimento))], y=dias_vencimento.values, 
           name="Dias Vencimento", marker_color='orange'),
    row=3, col=1
)

# Comparação Receita vs Despesas
categories = ['Shopee Receita', 'Shopee Despesas', 'Financeiro Quitado', 'Financeiro A Vencer']
values = [shopee_receita, shopee_despesas, financeiro_quitado, financeiro_a_vencer]
colors = ['#2ECC71', '#E74C3C', '#3498DB', '#E67E22']
fig.add_trace(
    go.Bar(x=categories, y=values, name="Comparação", marker_color=colors),
    row=3, col=2
)

# Projeção de Pagamentos
vencimentos_proj = df_financeiro[df_financeiro['situacao'] == 'A vencer'].copy()
vencimentos_proj['mes_vencimento'] = vencimentos_proj['data_vencimento'].dt.to_period('M')
pagamentos_mensais = vencimentos_proj.groupby('mes_vencimento')['valor_saldo_devedor'].sum()
fig.add_trace(
    go.Bar(x=[str(period) for period in pagamentos_mensais.index], y=pagamentos_mensais.values, 
           name="Projeção", marker_color='steelblue'),
    row=3, col=3
)

# Indicadores de Performance
indicadores = ['ROAS Médio', 'CTR Médio', 'ROI Shopee', '% Quitado']
valores_indicadores = [shopee_roas_medio, shopee_ctr_medio, shopee_roi, percentual_quitado]
fig.add_trace(
    go.Bar(x=indicadores, y=valores_indicadores, name="Indicadores", marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']),
    row=4, col=1
)

# 3.4 Configurar Layout
fig.update_layout(
    title={
        'text': "📊 DASHBOARD INTERATIVO - SHOPEE + FINANCEIRO",
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 24}
    },
    height=1200,
    showlegend=False,
    template="plotly_white"
)

# 4. CRIAR GRÁFICOS ESPECÍFICOS ADICIONAIS
print("\n📈 Criando gráficos específicos...")

# 4.1 Gráfico de Performance Temporal (se houver dados de data)
if not df_shopee.empty and 'Data de Início' in df_shopee.columns:
    df_shopee_temporal = df_shopee.dropna(subset=['Data de Início'])
    if not df_shopee_temporal.empty:
        df_shopee_temporal['mes'] = df_shopee_temporal['Data de Início'].dt.to_period('M')
        performance_mensal = df_shopee_temporal.groupby('mes').agg({
            'ROAS': 'mean',
            'CTR': 'mean',
            'Conversões': 'sum',
            'Receita direta': 'sum'
        }).reset_index()
        
        fig_temporal = go.Figure()
        
        # Adicionar múltiplas métricas
        fig_temporal.add_trace(go.Scatter(
            x=[str(period) for period in performance_mensal['mes']],
            y=performance_mensal['ROAS'],
            mode='lines+markers',
            name='ROAS',
            yaxis='y'
        ))
        
        fig_temporal.add_trace(go.Scatter(
            x=[str(period) for period in performance_mensal['mes']],
            y=performance_mensal['CTR'],
            mode='lines+markers',
            name='CTR (%)',
            yaxis='y2'
        ))
        
        fig_temporal.add_trace(go.Bar(
            x=[str(period) for period in performance_mensal['mes']],
            y=performance_mensal['Receita direta'],
            name='Receita (R$)',
            yaxis='y3'
        ))
        
        fig_temporal.update_layout(
            title="📈 Performance Temporal - Shopee",
            xaxis_title="Mês",
            yaxis=dict(title="ROAS", side="left"),
            yaxis2=dict(title="CTR (%)", side="right", overlaying="y"),
            yaxis3=dict(title="Receita (R$)", side="right", overlaying="y", position=1),
            height=500
        )
        
        fig_temporal.show()

# 4.2 Gráfico de Correlação
if not df_shopee.empty:
    # Selecionar colunas numéricas para correlação
    numeric_cols = ['Impressões', 'Cliques', 'CTR', 'Conversões', 'ROAS', 'ACOS', 'Receita direta', 'Despesas']
    correlation_data = df_shopee[numeric_cols].corr()
    
    fig_corr = go.Figure(data=go.Heatmap(
        z=correlation_data.values,
        x=correlation_data.columns,
        y=correlation_data.columns,
        colorscale='RdBu',
        zmid=0
    ))
    
    fig_corr.update_layout(
        title="🔗 Matriz de Correlação - Métricas Shopee",
        height=600
    )
    
    fig_corr.show()

# 5. CRIAR GRÁFICO DE GAUGE PARA KPIs PRINCIPAIS
print("\n🎯 Criando indicadores tipo gauge...")

# Gauge para ROI
fig_gauge_roi = go.Figure(go.Indicator(
    mode = "gauge+number+delta",
    value = shopee_roi,
    domain = {'x': [0, 1], 'y': [0, 1]},
    title = {'text': "ROI Shopee (%)"},
    delta = {'reference': 0},
    gauge = {
        'axis': {'range': [None, 100]},
        'bar': {'color': "darkblue"},
        'steps': [
            {'range': [0, 20], 'color': "lightgray"},
            {'range': [20, 50], 'color': "yellow"},
            {'range': [50, 100], 'color': "green"}
        ],
        'threshold': {
            'line': {'color': "red", 'width': 4},
            'thickness': 0.75,
            'value': 90
        }
    }
))

fig_gauge_roi.update_layout(height=400)
fig_gauge_roi.show()

# Gauge para Percentual Quitado
fig_gauge_quitado = go.Figure(go.Indicator(
    mode = "gauge+number+delta",
    value = percentual_quitado,
    domain = {'x': [0, 1], 'y': [0, 1]},
    title = {'text': "Percentual Quitado (%)"},
    delta = {'reference': 50},
    gauge = {
        'axis': {'range': [None, 100]},
        'bar': {'color': "darkgreen"},
        'steps': [
            {'range': [0, 30], 'color': "lightgray"},
            {'range': [30, 70], 'color': "yellow"},
            {'range': [70, 100], 'color': "green"}
        ],
        'threshold': {
            'line': {'color': "red", 'width': 4},
            'thickness': 0.75,
            'value': 90
        }
    }
))

fig_gauge_quitado.update_layout(height=400)
fig_gauge_quitado.show()

# 6. MOSTRAR DASHBOARD PRINCIPAL
print("\n📊 Exibindo dashboard principal...")
fig.show()

# 7. RELATÓRIO FINAL
print("\n📋 RELATÓRIO EXECUTIVO FINAL")
print("="*60)

print(f"\n🛒 PERFORMANCE SHOPEE:")
print(f"   💰 Receita Total: R$ {shopee_receita:,.2f}")
print(f"   💸 Despesas Total: R$ {shopee_despesas:,.2f}")
print(f"   📈 Lucro Líquido: R$ {shopee_lucro:,.2f}")
print(f"   🎯 ROI: {shopee_roi:.1f}%")
print(f"   📊 ROAS Médio: {shopee_roas_medio:.2f}")
print(f"   🖱️  CTR Médio: {shopee_ctr_medio:.2f}%")
print(f"   🛒 Total Conversões: {shopee_conversoes:.0f}")
print(f"   👁️  Total Impressões: {shopee_impressoes:,.0f}")

print(f"\n💰 SITUAÇÃO FINANCEIRA:")
print(f"   ✅ Total Quitado: R$ {financeiro_quitado:,.2f}")
print(f"   ⏰ Total a Vencer: R$ {financeiro_a_vencer:,.2f}")
print(f"   📊 Percentual Quitado: {percentual_quitado:.1f}%")

print(f"\n🎯 RECOMENDAÇÕES ESTRATÉGICAS:")
if shopee_roi > 20:
    print("   🚀 Excelente ROI - continue investindo pesadamente")
elif shopee_roi > 0:
    print("   ✅ ROI positivo - mantenha estratégia atual")
else:
    print("   ⚠️  ROI negativo - revise urgentemente a estratégia")

if percentual_quitado > 50:
    print("   🎉 Mais da metade já foi quitado - situação controlada")
else:
    print("   🔴 Menos da metade quitado - atenção ao fluxo de caixa")

if shopee_roas_medio > 3:
    print("   🏆 ROAS excelente - considere aumentar orçamento")
elif shopee_roas_medio > 1.5:
    print("   👍 ROAS bom - mantenha investimento")
else:
    print("   📉 ROAS baixo - otimize ou pause campanhas")

print(f"\n📊 PRÓXIMOS PASSOS:")
print("   1. 📈 Monitorar KPIs diariamente")
print("   2. 🎯 Ajustar lances baseado no ROAS")
print("   3. 💰 Planejar fluxo de caixa mensal")
print("   4. 🔄 Otimizar anúncios com baixa performance")
print("   5. 📱 Diversificar canais de marketing")

print("\n✅ Dashboard interativo criado com sucesso!")
print("🎨 Visualizações otimizadas e relatório executivo finalizado!")
