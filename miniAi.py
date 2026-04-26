def nivel_calcular(python,matematicas):
    nivel = (python+matematicas)/2
    return nivel

def evaluar(nivel,experiencia):
    if nivel >=85 and experiencia==True:
        return "Acceso total"
    elif nivel >= 70:
        return "Acceso limitado"
    else:
        return "Acceso denegado"


def sistema_ia(nombre,python,matematicas, experiencia=False):
    nivel = nivel_calcular(python,matematicas)
    resul= evaluar(nivel,experiencia)
    

    return f"Hola, {nombre}, tienes: {resul} (Tu nivel en python y matematicas es de: {nivel})"

respuesta=sistema_ia(nombre="Robert Smith", python=90, matematicas=87, experiencia=True,)

print(respuesta)                     