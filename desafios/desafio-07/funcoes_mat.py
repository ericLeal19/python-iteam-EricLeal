import math

def calcular_area_circulo(raio):
    """Calcula a área de um círculo dado o seu raio."""
    if raio < 0:
        raise ValueError("O raio não pode ser negativo.")
    return math.pi * (raio ** 2)


def calcular_volume_esfera(raio):
    """Calcula o volume de uma esfera dado o seu raio."""
    if raio < 0:
        raise ValueError("O raio não pode ser negativo.")
    return (4/3) * math.pi * (raio ** 3)


def calcular_hipotenusa(cateto_a, cateto_b):
    """Calcula a hipotenusa de um triângulo retângulo dados os catetos."""
    if cateto_a <= 0 or cateto_b <= 0:
        raise ValueError("Os catetos devem ser maiores que zero.")
    return math.hypot(cateto_a, cateto_b)