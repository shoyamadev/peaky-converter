INFLACAO = 66
COTACAO = 6.94

def normalizar_libra(valor, moeda):
    if moeda == "xelim":
        return valor / 20
    elif moeda == "libra":
        return valor
    else:
        return None

def aplicar_inflacao(valor):
    valor_ajustado = valor * INFLACAO
    return valor_ajustado

def converter_reais(valor):
    valor_em_reais = valor * COTACAO
    return valor_em_reais

def exibir_resultados(valor_original, moeda, valor_ajustado, valor_em_reais):
    print(f"\n{valor_original} {moeda}(s) em 1919...")
    print(f"Equivalem a {valor_ajustado:.2f} libras hoje")
    print(f"Ou seja, R$ {valor_em_reais:.2f} reais")

def main():
    while True:
        moeda = input("Qual moeda deseja consultar? (xelim ou libra): ").lower()
        try:
            valor = float(input("Digite o valor que deseja converter: "))
            if valor <= 0:
                print("Valor inválido. Por favor, insira um valor positivo.")
                continue
        except ValueError:
            print("Valor inválido. Por favor, insira um valor numérico.")
            continue
        valor_em_libras = normalizar_libra(valor, moeda)
        if valor_em_libras is None:
            print("Moeda inválida. Por favor, escolha 'xelim' ou 'libra'.")
            continue
        valor_ajustado = aplicar_inflacao(valor_em_libras)
        valor_em_reais = converter_reais(valor_ajustado)
        exibir_resultados(valor, moeda, valor_ajustado, valor_em_reais)
        resposta = input("\nDeseja realizar outra consulta? (s/n): ").lower()
        if resposta == 'n':
            print("Obrigado por usar o conversor!")
            break

main()