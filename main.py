from ieee754 import converter_numero

if __name__ == "__main__":
    print("=== Exemplos de Conversão IEEE 754 ===")
    # Abaixo está a lista de números que serão convertidos, fique a vontade para testar outros numeros! É simples, Altere os numeros da lista abaixo, lembrese de manter o formato correto separado por virgulas e caso queira numeros com casas decimais use ponto ao inves de virgula. 
    numeros = [10, -10, 77, 22, -0.1991, 157.333]
    
    for num in numeros:
        converter_numero(num)
        print("-" * 50)