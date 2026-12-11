#19)

valor= float(input("Digite o valor da compra : R$ :"))
if valor <100:
    print("Não houve desconto. Valor final é de R$ ",valor)
elif valor > 500:
    valor_final = valor * 0.8
    print(f"Valor acima de 500. Valor final é de R$ {valor_final}")
else:
    valor = valor *0.9
    print(f"Valor entre 100 e 500 . Valor final é de R$ {valor_final}")