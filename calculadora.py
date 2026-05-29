#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from operacoes import soma, subtracao, multiplicacao, divisao

def menu():
    """Exibe o menu da calculadora."""
    print("\n=== Calculadora Python ===")
    print("1. Adição")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")

print("5. Sair")
    return input("\nEscolha uma operação (1-5): ")

def executar_operacao(opcao, a, b):
    """Executa a operação escolhida."""
    if opcao == "1":
        resultado = soma(a, b)
        print(f"\n{a} + {b} = {resultado}")
    elif opcao == "2":
        resultado = subtracao(a, b)
        print(f"\n{a} - {b} = {resultado}")
    elif opcao == "3":
        resultado = multiplicacao(a, b)
        print(f"\n{a} × {b} = {resultado}")
    elif opcao == "4":
        try:
            resultado = divisao(a, b)
            print(f"\n{a} ÷ {b} = {resultado}")
        except ValueError as e:
            print(f"\nErro: {e}")
    else:
        print("\nOpção inválida!")

def main():
    """Função principal da calculadora."""
    print("Bem-vindo à Calculadora Python!")
    
    while True:
        opcao = menu()
        
        if opcao == "5":
            print("\nObrigado por usar a calculadora. Até logo!")
            break
        
        try:
            a = float(input("Digite o primeiro número: "))
            b = float(input("Digite o segundo número: "))
            executar_operacao(opcao, a, b)
        except ValueError:
            print("\nErro: Insira números válidos!")

if __name__ == "__main__":
    main()
