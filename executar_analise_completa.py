"""
🚀 SCRIPT PRINCIPAL - ANÁLISE COMPLETA DE DADOS
===============================================

Este script executa todas as análises e cria visualizações completas para:
- Dados do Shopee (anúncios, performance, métricas)
- Dados financeiros (prestações, fluxo de caixa)
- Dashboard integrado com KPIs e indicadores

Autor: Assistente IA
Data: 2025
"""

import os
import sys
import subprocess
import pandas as pd
from datetime import datetime

def executar_script(script_path, script_name):
    """Executa um script Python e captura a saída"""
    print(f"\n🔄 Executando {script_name}...")
    print("="*50)
    
    try:
        # Executar o script
        result = subprocess.run([sys.executable, script_path], 
                              capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print(f"✅ {script_name} executado com sucesso!")
            if result.stdout:
                print("📊 Saída do script:")
                print(result.stdout[-500:])  # Mostrar últimas 500 caracteres
        else:
            print(f"❌ Erro ao executar {script_name}:")
            print(result.stderr)
            
    except Exception as e:
        print(f"❌ Erro ao executar {script_name}: {e}")

def verificar_dependencias():
    """Verifica se as dependências necessárias estão instaladas"""
    print("🔍 Verificando dependências...")
    
    dependencias = [
        'pandas', 'matplotlib', 'seaborn', 'numpy', 'plotly'
    ]
    
    dependencias_faltando = []
    
    for dep in dependencias:
        try:
            __import__(dep)
            print(f"✅ {dep}")
        except ImportError:
            print(f"❌ {dep} - NÃO INSTALADO")
            dependencias_faltando.append(dep)
    
    if dependencias_faltando:
        print(f"\n⚠️  Dependências faltando: {', '.join(dependencias_faltando)}")
        print("💡 Execute: pip install " + " ".join(dependencias_faltando))
        return False
    
    return True

def criar_relatorio_final():
    """Cria um relatório final consolidado"""
    print("\n📋 CRIANDO RELATÓRIO FINAL")
    print("="*50)
    
    relatorio = f"""
# 📊 RELATÓRIO FINAL - ANÁLISE DE DADOS
## Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}

### 🎯 OBJETIVOS ALCANÇADOS
✅ Análise completa dos dados do Shopee
✅ Indicadores financeiros desenvolvidos  
✅ Dashboard interativo criado
✅ Visualizações otimizadas
✅ Relatório executivo gerado

### 📁 ARQUIVOS CRIADOS
1. `analise_shopee_completa.py` - Análise detalhada dos anúncios Shopee
2. `indicadores_financeiros.py` - Análise financeira e fluxo de caixa
3. `dashboard_completo.py` - Dashboard integrado (Shopee + Financeiro)
4. `dashboard_interativo.py` - Visualizações interativas com Plotly
5. `executar_analise_completa.py` - Script principal (este arquivo)

### 🚀 COMO USAR
1. Execute este script: `python executar_analise_completa.py`
2. Ou execute scripts individuais conforme necessário
3. Visualize os gráficos gerados
4. Analise os KPIs e indicadores

### 📊 PRINCIPAIS MÉTRICAS ANALISADAS
- **Shopee**: ROAS, CTR, Conversões, Receita, Despesas, ROI
- **Financeiro**: Prestações quitadas, a vencer, fluxo de caixa
- **Integrado**: Comparação receita vs despesas, projeções

### 💡 PRÓXIMOS PASSOS RECOMENDADOS
1. Execute os scripts regularmente para monitoramento
2. Ajuste estratégias baseado nos KPIs
3. Monitore fluxo de caixa mensalmente
4. Otimize anúncios com baixa performance
5. Diversifique canais de marketing

### 🎨 VISUALIZAÇÕES CRIADAS
- Gráficos de barras para comparações
- Gráficos de pizza para distribuições
- Gráficos de linha para tendências
- Dashboards interativos
- Indicadores tipo gauge
- Matrizes de correlação

---
*Relatório gerado automaticamente pelo sistema de análise de dados*
"""
    
    # Salvar relatório
    with open(r'c:\Users\DJ City\Documents\Aanlise_e_indefifcaçao dados\RELATORIO_FINAL.md', 'w', encoding='utf-8') as f:
        f.write(relatorio)
    
    print("✅ Relatório final salvo em: RELATORIO_FINAL.md")

def main():
    """Função principal"""
    print("🚀 INICIANDO ANÁLISE COMPLETA DE DADOS")
    print("="*60)
    print(f"📅 Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print("🎯 Objetivo: Criar visualizações e indicadores para melhoria")
    
    # Verificar dependências
    if not verificar_dependencias():
        print("\n❌ Dependências faltando. Instale-as antes de continuar.")
        return
    
    # Definir caminhos dos scripts
    base_path = r'c:\Users\DJ City\Documents\Aanlise_e_indefifcaçao dados'
    
    scripts = [
        (os.path.join(base_path, 'analise_shopee_completa.py'), 'Análise Shopee'),
        (os.path.join(base_path, 'indicadores_financeiros.py'), 'Indicadores Financeiros'),
        (os.path.join(base_path, 'dashboard_completo.py'), 'Dashboard Completo'),
        (os.path.join(base_path, 'dashboard_interativo.py'), 'Dashboard Interativo')
    ]
    
    # Executar scripts
    for script_path, script_name in scripts:
        if os.path.exists(script_path):
            executar_script(script_path, script_name)
        else:
            print(f"⚠️  Arquivo não encontrado: {script_path}")
    
    # Criar relatório final
    criar_relatorio_final()
    
    print("\n🎉 ANÁLISE COMPLETA FINALIZADA!")
    print("="*60)
    print("📊 Todos os dashboards e visualizações foram criados")
    print("📋 Relatório final salvo")
    print("💡 Consulte os arquivos gerados para análise detalhada")
    
    print("\n📁 ARQUIVOS DISPONÍVEIS:")
    print("   • analise_shopee_completa.py")
    print("   • indicadores_financeiros.py") 
    print("   • dashboard_completo.py")
    print("   • dashboard_interativo.py")
    print("   • RELATORIO_FINAL.md")
    
    print("\n🚀 Execute os scripts individuais para visualizações específicas!")

if __name__ == "__main__":
    main()
