descVIP = 0.20
descFuncionario = 0.15
descNormal = 0.05

#Validação do Valor
while True:
    try:
        valorDaCompra = float(input("Digite o valor da compra: R$ "))
        if valorDaCompra <= 0:
            print("O valor deve ser maio que zero!")
            continue
        break
    except ValueError:
        print("Digite apenas número! Ex: 150, 50")

#Validação da Categoria
while True:
    try:
        categoria = int(input("Digite sua categoria: 1 - VIP | 2 - Funcionário | 3 - Normal: "))
        if categoria < 1 or categoria > 3:
            print("Categoria inválida! Digite 1, 2 ou 3")
            continue
        break
    except ValueError:
        print("Digite apenas números! 1, 2 ou 3")

if categoria == 1:
    desconto = descVIP
    nomeCat = "VIP"
elif categoria == 2:
    desconto = descFuncionario
    nomeCat = "Funcionário"
elif categoria == 3:
    desconto = descNormal
    nomeCat ="Normal"
else:
    desconto = 0
    nomeCat = "Categoria inválida"

if desconto > 0:
    valorFinal = valorDaCompra - (valorDaCompra * desconto)
    print(f"Categoria: {nomeCat}")
    print(f"Desconto aplicado: {desconto*100}%")
    print(f"Valor final: R${valorFinal:.2f}")

    if valorDaCompra > 500:
        if categoria == 1:
            print("Você ganhou FRETE GRÁTIS!")
        else:
            print("Parabéns! Sua compra tem benefício de frete.")
    else:
        print("Compras acima de R$500 tem benfíciosa de frete")
else:
    print("Categoria iválida. Nenhum desconto aplicado")
