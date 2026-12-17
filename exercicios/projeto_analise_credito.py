import math
import random

# ==========================================
# 1. ENTRADA E TRATAMENTO DE DADOS (Strings)
# ==========================================
print("-" * 50)
print("SISTEMA CORPORATIVO DE ANÁLISE DE CRÉDITO v1.0")
print("-" * 50)

nome_cliente = input("Digite o nome completo do cliente: ").strip().title()
nome_primeiro = nome_cliente.split()[0]

# Validação simples de CPF usando conceitos do Mundo 1
cpf_bruto = input("Digite o CPF (apenas números): ").strip()
cpf_valido = cpf_bruto.isnumeric() and len(cpf_bruto) == 11

# Dados financeiros
renda_mensal = float(input("Renda mensal do cliente (R$): "))
valor_solicitado = float(input("Valor do empréstimo solicitado (R$): "))
parcelas_desejadas = int(input("Quantidade de parcelas (meses): "))

print("\n" + "="*40)
print("INICIANDO PROCESSAMENTO DOS INDICADORES")
print("="*40)

# ==========================================
# 2. SIMULAÇÃO DE VARIÁVEIS DE MERCADO (Random)
# ==========================================
# O mercado corporativo oscila. Vamos simular a taxa de juros base (CDI) e o Score
cdi_mercado = random.uniform(10.5, 13.5) # Simula variação de 10.5% a 13.5%
score_interno = random.randint(300, 1000) # Score de crédito do cliente (Serasa simulado)

# Redutor de score caso o CPF seja inválido (simulação de fraude/erro cadastral)
if not cpf_valido:
    score_interno = score_interno - 200

# ==========================================
# 3. CÁLCULOS MATEMÁTICOS FINANCEIROS (Math e Aritmética)
# ==========================================
# Cálculo da taxa de juros final baseada no risco (quanto menor o score, maior o risco e o juro)
if score_interno < 500:
    taxa_risco = 0.05  # 5% ao mês
elif score_interno < 700:
    taxa_risco = 0.03  # 3% ao mês
else:
    taxa_risco = 0.015 # 1.5% ao mês

# Fórmula de Juros Compostos: M = P * (1 + i)^t
valor_total_pagar = valor_solicitado * math.pow((1 + taxa_risco), parcelas_desejadas)

# Arredondamento corporativo (evitando centavos quebrados complexos na parcela)
parcela_mensal = math.ceil(valor_total_pagar / parcelas_desejadas)

# Métrica de Risco Essencial: Comprometimento de Renda (Máximo 30%)
comprometimento_renda = (parcela_mensal / renda_mensal) * 100

# ==========================================
# 4. MOTOR DE DECISÃO CORPORATIVA (Condicionais)
# ==========================================
aprovado = True
motivo_recusa = ""

if comprometimento_renda > 30:
    aprovado = False
    motivo_recusa = "Comprometimento de renda superior a 30%."
elif score_interno < 400:
    aprovado = False
    motivo_recusa = "Score de crédito abaixo da régua de corte mínima (400)."
elif not cpf_valido:
    aprovado = False
    motivo_recusa = "Inconsistência cadastral crítica (CPF Inválido)."

# ==========================================
# 5. EMISSÃO DO RELATÓRIO ANALÍTICO (Output formatado)
# ==========================================
print(f"\nAnalista responsável pelo caso de: {nome_primeiro}")
print(f"Score de Risco Calculado: {score_interno} pontos")
print(f"Taxa de Juros Aplicada ao Perfil: {taxa_risco * 100:.2f}% a.m. (CDI Base: {cdi_mercado:.2f}%)")
print(f"Valor Total Final do Contrato: R$ {valor_total_pagar:.2f}")
print(f"Parcela Mensal Calculada (com arredondamento superior): R$ {parcela_mensal},00")
print(f"Comprometimento Real de Renda: {comprometimento_renda:.2f}%")
print("-" * 40)

if aprovado:
    print(f"STATUS FINAL: ✅ CRÉDITO APROVADO PARA {nome_cliente.upper()}")
    print("Ação: Enviar contrato digital para assinatura.")
else:
    print(f"STATUS FINAL: ❌ CRÉDITO RECUSADO")
    print(f"Motivo Comercial: {motivo_recusa}")
print("-" * 50)
