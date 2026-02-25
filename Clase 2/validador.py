
# Verifica si un número es par
def es_par(numero):
    return numero % 2 == 0

# Verifica si un número es positivo
def es_positivo(numero):
    return numero > 0

# Verifica si una cadena es un correo electrónico válido
def es_correo_valido(correo):
    return "@" in correo and "." in correo 