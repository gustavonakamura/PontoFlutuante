# Conversor IEEE 754

Conversor de números decimais para o padrão IEEE 754 de 32 bits.

## Como usar

Execute o programa:
```
python3 main.py
```

Para converter outros números, edite a lista em `main.py`:
```python
numeros = [10, -10, 77, 22, -0.1976, 157.333]
```

## Funcionamento

O programa converte números para o formato IEEE 754:
- **Sinal**: 1 bit (0 = positivo, 1 = negativo)
- **Expoente**: 8 bits (com viés de 127)
- **Mantissa**: 23 bits (fração normalizada)

## Exemplo

```python
from ieee754 import converter_numero

converter_numero(10)
```

Resultado:
```
Número: 10
IEEE 754 (binário): 01000001001000000000000000000000
IEEE 754 (hex): 41200000
Sinal: 0
Expoente: 10000010
Mantissa: 01000000000000000000000
```