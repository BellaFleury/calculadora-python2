def divisao(a, b):
    """Realiza a divisão de dois números.
    
    Args:
        a: Primeiro número
        b: Segundo número
        
    Returns:
        A divisão de a e b
        
    Raises:
        ValueError: Se b for zero
    """
    if b == 0:
        raise ValueError("Erro: Divisão por zero não é permitida")
    return a / b
