# Relatório - Conversor IEEE 754

## O que eu fiz

Fiz um programa que converte números normais para o formato IEEE 754 de 32 bits. Basicamente o código pega um número tipo 10 ou -5.75 e transforma no jeito que o computador guarda internamente.

O processo funciona assim: primeiro converto pra binário, depois normalizo, e por último monto tudo no padrão IEEE com 1 bit de sinal, 8 de expoente e 23 de mantissa.

Exemplo rápido do número 10:
```
10 vira 1010 em binário
Normalizado fica 1.010 × 2³
Resultado final: 01000001001000000000000000000000
```

## Coisa que eu notei

### O problema da precisão

Descobri que tem vários números que o computador não consegue guardar corretamente. Tipo o 0.1 - parece simples, mas em binário ele não tem fim. Por isso que quando a gente faz 0.1 + 0.2 no Python às vezes não dá exatamente 0.3, dá 0.30000000000000004.

Isso me lembrou de quando eu tentava medir algo com uma régua velha que tinha algumas marcações apagadas. Você faz o melhor chute possível, mas não dá pra ser 100% exato.

### Onde isso importa

Fui pesquisar e vi que isso causa problema em várias situações:
- Bancos não podem usar float normal porque o erro acumula e some/aparece dinheiro do nada

## O que testei

Rodei o programa com uns números diferentes:
- Números inteiros tipo 10, 77, 22 funcionaram bem
- Negativos tipo -10 também
- Decimais tipo -0.1991 e 157.333 funcionam mas perdem um pouco de precisão
- Zero precisei tratar separado senão dava erro

## conclusão

Achei interessante ver como funciona por dentro. A gente usa float todo dia mas nunca para pra pensar que tem essas limitações. O padrão IEEE 754 resolve o problema pra maioria dos casos, mas não é perfeito. Tem que saber quando usar e quando procurar outra solução.