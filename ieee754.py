def decimal_para_binario(parte_inteira, parte_fracionaria):
    # converte parte inteira
    if parte_inteira == 0:
        binario_inteiro = '0'
    else:
        binario_inteiro = ''
        while parte_inteira > 0:
            binario_inteiro = str(parte_inteira % 2) + binario_inteiro
            parte_inteira //= 2
    
    # converte parte fracionaria
    binario_fracionario = ''
    contador = 0
    while parte_fracionaria > 0 and contador < 50:
        parte_fracionaria *= 2
        if parte_fracionaria >= 1:
            binario_fracionario += '1'
            parte_fracionaria -= 1
        else:
            binario_fracionario += '0'
        contador += 1
    
    return binario_inteiro, binario_fracionario


def normalizar(binario_inteiro, binario_fracionario):
    # junta as partes
    numero_completo = binario_inteiro + binario_fracionario
    
    # acha o primeiro 1
    pos_primeiro_um = numero_completo.find('1')
    
    if pos_primeiro_um == -1:
        return '0', 0
    
    # calcula expoente
    if pos_primeiro_um < len(binario_inteiro):
        expoente = len(binario_inteiro) - pos_primeiro_um - 1
    else:
        expoente = -(pos_primeiro_um - len(binario_inteiro) + 1)
    
    # mantissa (parte depois do primeiro 1)
    mantissa = numero_completo[pos_primeiro_um + 1:]
    
    return mantissa, expoente


def float_para_ieee754(numero):
    # caso seja zero
    if numero == 0:
        return '0' * 32
    
    # trata o sinal
    if numero < 0:
        sinal = '1'
        numero = abs(numero)
    else:
        sinal = '0'
    
    # separa em inteiro e fracionario
    parte_inteira = int(numero)
    parte_fracionaria = numero - parte_inteira
    
    # converte para binario
    binario_inteiro, binario_fracionario = decimal_para_binario(parte_inteira, parte_fracionaria)
    
    # normaliza
    mantissa, expoente = normalizar(binario_inteiro, binario_fracionario)
    
    # calcula expoente com vies (127 para 32 bits)
    expoente_com_vies = expoente + 127
    
    # converte expoente para binario de 8 bits
    expoente_binario = bin(expoente_com_vies)[2:].zfill(8)
    
    # ajusta mantissa para 23 bits
    mantissa = mantissa[:23].ljust(23, '0')
    
    # monta o resultado
    ieee754 = sinal + expoente_binario + mantissa
    
    return ieee754


def ieee754_para_hex(ieee754_bin):
    # converte de binario para hexadecimal
    hex_str = hex(int(ieee754_bin, 2))[2:].upper().zfill(8)
    return hex_str


def converter_numero(numero):
    ieee754_bin = float_para_ieee754(numero)
    ieee754_hex = ieee754_para_hex(ieee754_bin)
    
    print(f"\nNúmero: {numero}")
    print(f"IEEE 754 (binário): {ieee754_bin}")
    print(f"IEEE 754 (hex): {ieee754_hex}")
    print(f"Sinal: {ieee754_bin[0]}")
    print(f"Expoente: {ieee754_bin[1:9]}")
    print(f"Mantissa: {ieee754_bin[9:]}")
    
    return ieee754_bin, ieee754_hex